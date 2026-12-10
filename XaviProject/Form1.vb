Imports System.Diagnostics
Imports System.IO
Imports System.Threading.Tasks
Imports System.Text

Public Class Form1

    ' VARIABLES GLOBALES

    Dim contadorPestañas As Integer = 1
    Dim pestañaHoverX As Integer = -1
    Dim timerEjecucion As New Timer()

    ' Ejecución y consola interactiva
    Private procesoPrograma As Process = Nothing
    Private compilando As Boolean = False
    Private txtEntradaPrograma As TextBox
    Private btnEnviarEntrada As Button
    Private lblEntrada As Label




    ' INICIALIZACIÓN

    Private Sub Form1_Load(sender As Object, e As EventArgs) Handles MyBase.Load
        ConfigurarTabControl()
        ConfigurarTimer()
        ConfigurarEntradaPrograma()
        SplitContainer1.Panel2Collapsed = True
        NuevoToolStripMenuItem_Click(Nothing, Nothing)
    End Sub

    Private Sub ConfigurarTabControl()
        TabControl.DrawMode = TabDrawMode.OwnerDrawFixed
        TabControl.Padding = New Point(20, 4)
    End Sub

    Private Sub ConfigurarTimer()
        timerEjecucion.Interval = 800
        timerEjecucion.Stop()
        AddHandler timerEjecucion.Tick, AddressOf TimerEjecucion_Tick
    End Sub

    Private Sub TimerEjecucion_Tick(sender As Object, e As EventArgs)
        timerEjecucion.Stop()
        EjecutarAnalisis(False)
    End Sub




    ' GESTIÓN DE PESTAÑAS Y EDITOR

    Private Function CrearEditor() As RichTextBox
        Dim editor As New RichTextBox
        editor.AcceptsTab = True
        editor.Dock = DockStyle.Fill
        editor.Font = New Font("Consolas", 11)
        editor.Multiline = True
        Return editor
    End Function

    Private Function CrearPanelLineas() As Panel
        Dim panel As New Panel
        panel.Width = 40
        panel.Dock = DockStyle.Left
        panel.BackColor = Color.LightGray
        Return panel
    End Function

    Private Function CrearPestaña(titulo As String, rutaArchivo As String) As TabPage
        Dim pestaña As New TabPage With {
            .Text = titulo,
            .ToolTipText = rutaArchivo
        }

        Dim contenedor As New Panel With {.Dock = DockStyle.Fill}
        Dim panelLineas As Panel = CrearPanelLineas()
        Dim editor As RichTextBox = CrearEditor()

        AddHandler editor.TextChanged, AddressOf EditorTextChanged
        AddHandler editor.VScroll, AddressOf EditorScroll
        AddHandler panelLineas.Paint, Sub(s, ev) DibujarLineas(editor, panelLineas, ev)

        contenedor.Controls.Add(editor)
        contenedor.Controls.Add(panelLineas)
        pestaña.Controls.Add(contenedor)
        pestaña.Tag = editor

        Return pestaña
    End Function

    Private Function ObtenerEditorActivo() As RichTextBox
        If TabControl.SelectedTab Is Nothing Then Return Nothing
        Return CType(TabControl.SelectedTab.Tag, RichTextBox)
    End Function





    ' MENÚ ARCHIVO

    Private Sub NuevoToolStripMenuItem_Click(sender As Object, e As EventArgs) Handles NuevoToolStripMenuItem.Click
        Dim pestaña As TabPage = CrearPestaña("Sin_titulo" & contadorPestañas, "")
        TabControl.TabPages.Add(pestaña)
        TabControl.SelectedTab = pestaña
        contadorPestañas += 1
    End Sub

    Private Sub AbrirToolStripMenuItem_Click(sender As Object, e As EventArgs) Handles AbrirToolStripMenuItem.Click
        Dim dialogo As New OpenFileDialog With {
            .Filter = "Archivos JIN (*.jin)|*.jin|Todos los archivos (*.*)|*.*",
            .Title = "Abrir archivo"
        }

        If dialogo.ShowDialog() <> DialogResult.OK Then Exit Sub

        ' Verificar si ya está abierto
        For Each tab As TabPage In TabControl.TabPages
            If tab.ToolTipText = dialogo.FileName Then
                TabControl.SelectedTab = tab
                MessageBox.Show("El archivo ya está abierto.", "Información", MessageBoxButtons.OK, MessageBoxIcon.Information)
                Exit Sub
            End If
        Next

        Dim pestaña As TabPage = CrearPestaña(IO.Path.GetFileName(dialogo.FileName), dialogo.FileName)
        CType(pestaña.Tag, RichTextBox).Text = IO.File.ReadAllText(dialogo.FileName)

        TabControl.TabPages.Add(pestaña)
        TabControl.SelectedTab = pestaña
    End Sub

    Private Sub GuardarToolStripMenuItem_Click(sender As Object, e As EventArgs) Handles GuardarToolStripMenuItem.Click
        Dim editor As RichTextBox = ObtenerEditorActivo()
        If editor Is Nothing Then Exit Sub

        If String.IsNullOrEmpty(TabControl.SelectedTab.ToolTipText) Then
            GuardarComoToolStripMenuItem_Click(sender, e)
        Else
            IO.File.WriteAllText(TabControl.SelectedTab.ToolTipText, editor.Text)
            MarcarPestañaGuardada()
        End If
    End Sub

    Private Sub GuardarComoToolStripMenuItem_Click(sender As Object, e As EventArgs) Handles GuardarComoToolStripMenuItem.Click
        Dim editor As RichTextBox = ObtenerEditorActivo()
        If editor Is Nothing Then Exit Sub

        Dim dialogo As New SaveFileDialog With {
            .Filter = "Archivos JIN (*.jin)|*.jin|Todos los archivos (*.*)|*.*",
            .Title = "Guardar como",
            .FileName = TabControl.SelectedTab.Text.Replace("*", "")
        }

        If dialogo.ShowDialog() <> DialogResult.OK Then Exit Sub

        IO.File.WriteAllText(dialogo.FileName, editor.Text)
        TabControl.SelectedTab.ToolTipText = dialogo.FileName
        TabControl.SelectedTab.Text = IO.Path.GetFileName(dialogo.FileName)
    End Sub

    Private Sub CerrarToolStripMenuItem_Click(sender As Object, e As EventArgs) Handles CerrarToolStripMenuItem.Click
        If TabControl.TabPages.Count = 0 Then Exit Sub

        Dim tab As TabPage = TabControl.SelectedTab
        Dim editor As RichTextBox = ObtenerEditorActivo()
        If editor Is Nothing Then Exit Sub

        If editor.Modified AndAlso Not ConfirmarGuardado(tab) Then Exit Sub

        TabControl.TabPages.Remove(tab)
    End Sub

    Private Sub SalirToolStripMenuItem_Click(sender As Object, e As EventArgs) Handles SalirToolStripMenuItem.Click
        If Not VerificarArchivosNoGuardados() Then Exit Sub
        Me.Close()
    End Sub





    ' MENÚ EDITAR

    Private Sub CortarToolStripMenuItem_Click(sender As Object, e As EventArgs) Handles CortarToolStripMenuItem.Click
        ObtenerEditorActivo()?.Cut()
    End Sub

    Private Sub CopiarToolStripMenuItem_Click(sender As Object, e As EventArgs) Handles CopiarToolStripMenuItem.Click
        ObtenerEditorActivo()?.Copy()
    End Sub

    Private Sub PegarToolStripMenuItem_Click(sender As Object, e As EventArgs) Handles PegarToolStripMenuItem.Click
        ObtenerEditorActivo()?.Paste()
    End Sub

    Private Sub DeshacerToolStripMenuItem_Click(sender As Object, e As EventArgs) Handles DeshacerToolStripMenuItem.Click
        ObtenerEditorActivo()?.Undo()
    End Sub

    Private Sub RehacerToolStripMenuItem_Click(sender As Object, e As EventArgs) Handles RehacerToolStripMenuItem.Click
        ObtenerEditorActivo()?.Redo()
    End Sub

    Private Sub SeleccionarTodoToolStripMenuItem_Click(sender As Object, e As EventArgs) Handles SeleccionarTodoToolStripMenuItem.Click
        ObtenerEditorActivo()?.SelectAll()
    End Sub




    ' MENÚ ANALIZADOR

    Private Sub LèxicoToolStripMenuItem_Click(sender As Object, e As EventArgs) Handles LèxicoToolStripMenuItem.Click
        SplitContainer1.Panel2Collapsed = False
    End Sub

    Private Sub SìntactoToolStripMenuItem_Click(sender As Object, e As EventArgs) Handles SìntactoToolStripMenuItem.Click
        SplitContainer1.Panel2Collapsed = False
    End Sub

    Private Sub EjecutarToolStripMenuItem_Click(sender As Object, e As EventArgs) Handles EjecutarToolStripMenuItem.Click
        timerEjecucion.Stop()
        EjecutarAnalisis(True)
    End Sub

    ' ================================================================
    ' CONSOLA INTERACTIVA: campo de entrada debajo de RichTextBox2.
    ' ================================================================
    Private Sub ConfigurarEntradaPrograma()
        Dim panel As Control = RichTextBox2.Parent

        Dim barra As New Panel With {
            .Dock = DockStyle.Bottom,
            .Height = 34
        }

        lblEntrada = New Label With {
            .Text = "Entrada:",
            .Dock = DockStyle.Left,
            .Width = 65,
            .TextAlign = ContentAlignment.MiddleLeft
        }

        btnEnviarEntrada = New Button With {
            .Text = "Enviar",
            .Dock = DockStyle.Right,
            .Width = 75,
            .Enabled = False
        }

        txtEntradaPrograma = New TextBox With {
            .Dock = DockStyle.Fill,
            .Enabled = False
        }

        AddHandler btnEnviarEntrada.Click, AddressOf EnviarEntrada
        AddHandler txtEntradaPrograma.KeyDown, AddressOf Entrada_KeyDown

        barra.Controls.Add(txtEntradaPrograma)
        barra.Controls.Add(lblEntrada)
        barra.Controls.Add(btnEnviarEntrada)
        panel.Controls.Add(barra)
        barra.BringToFront()
    End Sub

    Private Sub Entrada_KeyDown(sender As Object, e As KeyEventArgs)
        If e.KeyCode = Keys.Enter Then
            e.SuppressKeyPress = True
            EnviarEntrada(Nothing, EventArgs.Empty)
        End If
    End Sub

    Private Sub EnviarEntrada(sender As Object, e As EventArgs)
        If procesoPrograma Is Nothing Then Return
        Try
            If procesoPrograma.HasExited Then Return
            Dim dato As String = txtEntradaPrograma.Text
            procesoPrograma.StandardInput.WriteLine(dato)
            procesoPrograma.StandardInput.Flush()
            txtEntradaPrograma.Clear()
        Catch ex As Exception
            RichTextBox2.AppendText(Environment.NewLine &
                                    "ERROR al enviar entrada: " & ex.Message & Environment.NewLine)
        End Try
    End Sub

    Private Sub HabilitarEntrada(permitir As Boolean)
        txtEntradaPrograma.Enabled = permitir
        btnEnviarEntrada.Enabled = permitir
        If permitir Then txtEntradaPrograma.Focus()
    End Sub

    ' ================================================================
    ' COMPILAR MiniLang y, solo al pulsar Ejecutar, interpretar AST con Python.
    ' ================================================================
    Private Async Sub EjecutarAnalisis(Optional ejecutarPrograma As Boolean = False)
        If compilando Then Return
        If procesoPrograma IsNot Nothing Then
            Try
                If Not procesoPrograma.HasExited Then
                    If ejecutarPrograma Then
                        RichTextBox2.AppendText(Environment.NewLine &
                            "El programa anterior sigue ejecutándose." & Environment.NewLine)
                    End If
                    Return
                End If
            Catch
            End Try
        End If

        Dim editor As RichTextBox = ObtenerEditorActivo()
        If editor Is Nothing Then Return

        Dim rutaEntrada As String = TabControl.SelectedTab.ToolTipText
        If String.IsNullOrWhiteSpace(rutaEntrada) Then
            If ejecutarPrograma Then
                RichTextBox2.Text = "Guarda tu archivo MiniLang antes de ejecutar."
                SplitContainer1.Panel2Collapsed = False
            End If
            Return
        End If

        compilando = True
        Try
            IO.File.WriteAllText(rutaEntrada, editor.Text)

            Dim rutaRaiz As String = IO.Path.GetFullPath(
                IO.Path.Combine(AppDomain.CurrentDomain.BaseDirectory, "..", "..", ".."))
            Dim carpetaPython As String = IO.Path.Combine(rutaRaiz, "Python")
            Dim rutaPython As String = IO.Path.Combine(carpetaPython, "main.py")
            Dim rutaPythonExe As String = IO.Path.Combine(carpetaPython, ".venv", "Scripts", "python.exe")
            Dim rutaCodigo As String = IO.Path.Combine(
                IO.Path.GetDirectoryName(rutaEntrada), "codigo_intermedio.txt")
            Dim rutaAst As String = IO.Path.Combine(
                IO.Path.GetDirectoryName(rutaEntrada), "programa_minilang_ast.json")

            SplitContainer1.Panel2Collapsed = False
            RichTextBox2.Clear()
            RichTextBox3.Clear()
            HabilitarEntrada(False)

            If Not IO.File.Exists(rutaPython) Then
                RichTextBox2.Text = "ERROR: no se encontró main.py en " & rutaPython
                Return
            End If
            If Not IO.File.Exists(rutaPythonExe) Then
                ' En equipos de compañeros no habrá necesariamente una carpeta .venv.
                rutaPythonExe = "python"
            End If

            ' Evitar mostrar código generado por compilaciones anteriores.
            If IO.File.Exists(rutaCodigo) Then IO.File.Delete(rutaCodigo)
            If IO.File.Exists(rutaAst) Then IO.File.Delete(rutaAst)

            Dim resPython As ResultadoProceso = Await LanzarProcesoAsync(
                rutaPythonExe, """" & rutaPython & """ """ & rutaEntrada & """", carpetaPython)

            Dim diagnostico As String = (resPython.Salida & vbCrLf & resPython.Error).Trim()
            Dim tuvoErrores As Boolean = (resPython.Codigo <> 0 OrElse
                diagnostico.IndexOf("ERROR Léxico", StringComparison.OrdinalIgnoreCase) >= 0 OrElse
                diagnostico.IndexOf("ERROR Sintáctico", StringComparison.OrdinalIgnoreCase) >= 0 OrElse
                diagnostico.IndexOf("ERROR Semántico", StringComparison.OrdinalIgnoreCase) >= 0 OrElse
                diagnostico.IndexOf("Traceback", StringComparison.OrdinalIgnoreCase) >= 0)

            If tuvoErrores Then
                RichTextBox2.Text = diagnostico
                Return
            End If

            If diagnostico.IndexOf("Compilación terminada sin errores",
                                  StringComparison.OrdinalIgnoreCase) < 0 Then
                RichTextBox2.Text = diagnostico & vbCrLf &
                    "No se recibió la confirmación de compilación; no se ejecutará C."
                Return
            End If

            If Not IO.File.Exists(rutaCodigo) Then
                RichTextBox2.Text = "MiniLang compiló, pero no se encontró: " & rutaCodigo
                Return
            End If

            RichTextBox3.Text = IO.File.ReadAllText(rutaCodigo)
            RichTextBox2.Text = "Compilación MiniLang correcta." & vbCrLf

            If Not ejecutarPrograma Then Return

            Dim rutaInterprete As String = IO.Path.Combine(carpetaPython, "interprete.py")
            If Not IO.File.Exists(rutaInterprete) Then
                RichTextBox2.AppendText("ERROR: falta interprete.py" & vbCrLf)
                Return
            End If
            If Not IO.File.Exists(rutaAst) Then
                RichTextBox2.AppendText("ERROR: no se generó el árbol del programa." & vbCrLf)
                Return
            End If

            RichTextBox2.AppendText(vbCrLf & "===== SALIDA DEL PROGRAMA =====" & vbCrLf)
            IniciarProgramaInteractivo(rutaPythonExe, rutaInterprete, rutaAst, carpetaPython)

        Catch ex As Exception
            RichTextBox2.AppendText(vbCrLf & "ERROR: " & ex.Message & vbCrLf)
        Finally
            compilando = False
        End Try
    End Sub

    Private Class ResultadoProceso
        Public Property Codigo As Integer
        Public Property Salida As String
        Public Property [Error] As String
    End Class

    Private Async Function LanzarProcesoAsync(
        ejecutable As String, argumentos As String, directorio As String) As Task(Of ResultadoProceso)

        Using p As New Process()
            p.StartInfo = New ProcessStartInfo With {
                .FileName = ejecutable,
                .Arguments = argumentos,
                .WorkingDirectory = directorio,
                .UseShellExecute = False,
                .RedirectStandardOutput = True,
                .RedirectStandardError = True,
                .CreateNoWindow = True
            }
            p.Start()
            Dim tSalida As Task(Of String) = p.StandardOutput.ReadToEndAsync()
            Dim tError As Task(Of String) = p.StandardError.ReadToEndAsync()
            Await Task.Run(Sub() p.WaitForExit())
            Return New ResultadoProceso With {
                .Codigo = p.ExitCode,
                .Salida = Await tSalida,
                .Error = Await tError
            }
        End Using
    End Function

    Private Sub IniciarProgramaInteractivo(
        rutaPythonExe As String, rutaInterprete As String,
        rutaAst As String, directorio As String)

        procesoPrograma = New Process()
        With procesoPrograma.StartInfo
            .FileName = rutaPythonExe
            .Arguments = "-u " & ChrW(34) & rutaInterprete & ChrW(34) &
                         " " & ChrW(34) & rutaAst & ChrW(34)
            .WorkingDirectory = directorio
            .UseShellExecute = False
            .RedirectStandardInput = True
            .RedirectStandardOutput = True
            .RedirectStandardError = True
            .CreateNoWindow = True
        End With
        procesoPrograma.EnableRaisingEvents = True
        AddHandler procesoPrograma.OutputDataReceived, AddressOf Programa_Mensaje
        AddHandler procesoPrograma.ErrorDataReceived, AddressOf Programa_Mensaje
        AddHandler procesoPrograma.Exited, AddressOf Programa_Termino
        procesoPrograma.Start()
        procesoPrograma.BeginOutputReadLine()
        procesoPrograma.BeginErrorReadLine()
        HabilitarEntrada(True)
    End Sub

    Private Sub Programa_Mensaje(sender As Object, e As DataReceivedEventArgs)
        If e.Data Is Nothing OrElse Me.IsDisposed OrElse Not Me.IsHandleCreated Then Return
        Me.BeginInvoke(New Action(Sub()
                                      RichTextBox2.AppendText(e.Data & vbCrLf)
                                      RichTextBox2.SelectionStart = RichTextBox2.TextLength
                                      RichTextBox2.ScrollToCaret()
                                  End Sub))
    End Sub

    Private Sub Programa_Termino(sender As Object, e As EventArgs)
        Dim p As Process = CType(sender, Process)
        Dim codigo As Integer = -1
        Try
            codigo = p.ExitCode
        Catch
        End Try
        If Me.IsDisposed OrElse Not Me.IsHandleCreated Then Return
        Me.BeginInvoke(New Action(Sub()
                                      HabilitarEntrada(False)
                                      RichTextBox2.AppendText(vbCrLf &
                                          "===== PROGRAMA FINALIZADO (código " & codigo & ") =====" & vbCrLf)
                                  End Sub))
    End Sub


    ' EVENTOS DEL EDITOR

    Private Sub EditorTextChanged(sender As Object, e As EventArgs)
        MarcarPestañaModificada()

        Dim editor As RichTextBox = CType(sender, RichTextBox)
        Dim panelLineas As Panel = ObtenerPanelLineas(editor)
        panelLineas?.Invalidate()

        timerEjecucion.Stop()
        timerEjecucion.Start()
    End Sub

    Private Sub EditorScroll(sender As Object, e As EventArgs)
        Dim editor As RichTextBox = CType(sender, RichTextBox)
        ObtenerPanelLineas(editor)?.Invalidate()
    End Sub

    Private Function ObtenerPanelLineas(editor As RichTextBox) As Panel
        Dim contenedor As Panel = TryCast(editor.Parent, Panel)
        If contenedor Is Nothing Then Return Nothing
        Return TryCast(contenedor.Controls(1), Panel)
    End Function





    ' DIBUJO DE NÚMEROS DE LÍNEA

    Private Sub DibujarLineas(editor As RichTextBox, panel As Panel, e As PaintEventArgs)
        Dim g As Graphics = e.Graphics
        g.Clear(panel.BackColor)

        Dim sf As New StringFormat With {.Alignment = StringAlignment.Far}
        Dim texto As String = editor.Text

        If texto.Length = 0 Then
            g.DrawString("1", editor.Font, Brushes.Black, New Rectangle(0, 0, panel.Width - 5, editor.Font.Height), sf)
            Exit Sub
        End If

        Dim pos0 As Point = editor.GetPositionFromCharIndex(0)
        g.DrawString("1", editor.Font, Brushes.Black, New Rectangle(0, pos0.Y, panel.Width - 5, editor.Font.Height), sf)

        Dim lineaNumero As Integer = 1
        For i As Integer = 0 To texto.Length - 1
            If texto(i) = vbLf Then
                lineaNumero += 1
                Dim pos As Point = editor.GetPositionFromCharIndex(i + 1)
                If pos.Y < panel.Height Then
                    g.DrawString(lineaNumero.ToString(), editor.Font, Brushes.Black,
                                 New Rectangle(0, pos.Y, panel.Width - 5, editor.Font.Height), sf)
                End If
            End If
        Next
    End Sub





    ' DIBUJO DE PESTAÑAS (X de cerrar)

    Private Sub TabControl_DrawItem(sender As Object, e As DrawItemEventArgs) Handles TabControl.DrawItem
        Dim tabPage As TabPage = TabControl.TabPages(e.Index)
        Dim rect As Rectangle = TabControl.GetTabRect(e.Index)
        Dim esSeleccionada As Boolean = (e.Index = TabControl.SelectedIndex)

        Dim colorFondo As Color = If(esSeleccionada, Color.FromArgb(158, 158, 158), SystemColors.Control)
        Using brocha As New SolidBrush(colorFondo)
            e.Graphics.FillRectangle(brocha, rect)
        End Using

        Dim colorTexto As Color = If(esSeleccionada, Color.White, Color.Black)
        TextRenderer.DrawText(e.Graphics, tabPage.Text, e.Font,
                              New Rectangle(rect.Left + 4, rect.Top + 4, rect.Width - 22, rect.Height - 2), colorTexto)

        Dim xRect As New Rectangle(rect.Right - 13, rect.Top, 14, 16)
        If e.Index = pestañaHoverX Then
            e.Graphics.FillRectangle(Brushes.Red, xRect)
            e.Graphics.DrawString("x", New Font("Arial", 9, FontStyle.Bold), Brushes.White, xRect)
        Else
            e.Graphics.DrawString("x", New Font("Arial", 9, FontStyle.Bold), Brushes.DarkRed, xRect)
        End If

        e.Graphics.DrawRectangle(Pens.Gray, rect)
    End Sub

    Private Sub TabControl_MouseMove(sender As Object, e As MouseEventArgs) Handles TabControl.MouseMove
        Dim nuevoHover As Integer = -1
        For i As Integer = 0 To TabControl.TabPages.Count - 1
            If New Rectangle(TabControl.GetTabRect(i).Right - 12, TabControl.GetTabRect(i).Top + 1, 14, 16).Contains(e.Location) Then
                nuevoHover = i
                Exit For
            End If
        Next
        If nuevoHover <> pestañaHoverX Then
            pestañaHoverX = nuevoHover
            TabControl.Invalidate()
        End If
    End Sub

    Private Sub TabControl_MouseLeave(sender As Object, e As EventArgs) Handles TabControl.MouseLeave
        pestañaHoverX = -1
        TabControl.Invalidate()
    End Sub

    Private Sub TabControl_MouseDown(sender As Object, e As MouseEventArgs) Handles TabControl.MouseDown
        For i As Integer = 0 To TabControl.TabPages.Count - 1
            Dim xRect As New Rectangle(TabControl.GetTabRect(i).Right - 16, TabControl.GetTabRect(i).Top - 2, 14, 14)
            If Not xRect.Contains(e.Location) Then Continue For

            Dim tab As TabPage = TabControl.TabPages(i)
            If tab.Text.Contains("*") Then
                Dim r = MessageBox.Show("¿Desea guardar los cambios?", "Guardar archivo",
                                        MessageBoxButtons.YesNoCancel, MessageBoxIcon.Question)
                If r = DialogResult.Cancel Then Exit Sub
                If r = DialogResult.Yes AndAlso Not GuardarArchivo(tab) Then Exit Sub
            End If

            TabControl.TabPages.Remove(tab)
            Exit For
        Next
    End Sub

    Private Sub TabControl_SelectedIndexChanged(sender As Object, e As EventArgs) Handles TabControl.SelectedIndexChanged
        Dim ruta As String = TabControl.SelectedTab?.ToolTipText
        Me.Text = If(String.IsNullOrEmpty(ruta),
                     If(TabControl.SelectedTab IsNot Nothing, TabControl.SelectedTab.Text, "Xavi Compiler") & " - Xavi Compiler",
                     ruta & " - Xavi Compiler")
    End Sub





    ' GUARDADO

    Private Function GuardarArchivo(tab As TabPage) As Boolean
        Dim editor As RichTextBox = TryCast(tab.Tag, RichTextBox)
        If editor Is Nothing Then Return False

        Dim sfd As New SaveFileDialog With {
            .Title = "Guardar archivo",
            .InitialDirectory = Environment.GetFolderPath(Environment.SpecialFolder.MyDocuments),
            .Filter = "Archivos JIN (*.jin)|*.jin|Todos los archivos (*.*)|*.*",
            .FileName = tab.Text.Replace("*", "")
        }

        If sfd.ShowDialog() <> DialogResult.OK Then Return False

        IO.File.WriteAllText(sfd.FileName, editor.Text)
        tab.ToolTipText = sfd.FileName
        tab.Text = IO.Path.GetFileName(sfd.FileName)
        Return True
    End Function

    Private Function ConfirmarGuardado(tab As TabPage) As Boolean
        Dim resultado = MessageBox.Show("Hay cambios sin guardar. ¿Deseas guardar?",
                                        "Confirmar", MessageBoxButtons.YesNoCancel, MessageBoxIcon.Warning)
        If resultado = DialogResult.Yes Then GuardarToolStripMenuItem_Click(Nothing, Nothing)
        Return resultado <> DialogResult.Cancel
    End Function

    Private Function VerificarArchivosNoGuardados() As Boolean
        For Each tab As TabPage In TabControl.TabPages
            If tab.Text.EndsWith("*") Then
                Dim resultado = MessageBox.Show("Hay archivos sin guardar. ¿Deseas guardarlos antes de salir?",
                                                "Confirmar salida", MessageBoxButtons.YesNoCancel, MessageBoxIcon.Warning)
                If resultado = DialogResult.Yes Then
                    TabControl.SelectedTab = tab
                    GuardarToolStripMenuItem_Click(Nothing, Nothing)
                ElseIf resultado = DialogResult.Cancel Then
                    Return False
                End If
            End If
        Next
        Return True
    End Function

    Private Sub MarcarPestañaModificada()
        If TabControl.SelectedTab IsNot Nothing AndAlso Not TabControl.SelectedTab.Text.EndsWith("*") Then
            TabControl.SelectedTab.Text &= "*"
        End If
    End Sub

    Private Sub MarcarPestañaGuardada()
        If TabControl.SelectedTab?.Text.EndsWith("*") Then
            TabControl.SelectedTab.Text = TabControl.SelectedTab.Text.TrimEnd("*"c)
        End If
    End Sub





    ' OTROS EVENTOS

    Private Sub Button1_Click(sender As Object, e As EventArgs) Handles Button1.Click
        SplitContainer1.Panel2Collapsed = Not SplitContainer1.Panel2Collapsed
    End Sub

    Private Sub AcercaDeToolStripMenuItem_Click(sender As Object, e As EventArgs) Handles AcercaDeToolStripMenuItem.Click
        Dim ventana As New AboutBox1()
        ventana.ShowDialog()
    End Sub

    Private Sub Form1_FormClosing(sender As Object, e As FormClosingEventArgs) Handles MyBase.FormClosing
        If Not VerificarArchivosNoGuardados() Then
            e.Cancel = True
            Return
        End If
        Try
            If procesoPrograma IsNot Nothing AndAlso Not procesoPrograma.HasExited Then
                procesoPrograma.Kill()
            End If
        Catch
        End Try
    End Sub

    Private Sub AccesosRapidos(sender As Object, e As EventArgs) Handles Nuevo.Click, Abrir.Click, Guardar.Click, GuardarComo.Click, CerrarPestaña.Click, Deshacer.Click, Rehacer.Click, Copiar.Click, Pegar.Click, Cortar.Click, SeleccionarTodo.Click, Ejecutar.Click
        Select Case True
            Case sender Is Nuevo : NuevoToolStripMenuItem_Click(sender, e)
            Case sender Is Abrir : AbrirToolStripMenuItem_Click(sender, e)
            Case sender Is Guardar : GuardarToolStripMenuItem_Click(sender, e)
            Case sender Is GuardarComo : GuardarComoToolStripMenuItem_Click(sender, e)
            Case sender Is CerrarPestaña : CerrarToolStripMenuItem_Click(sender, e)
            Case sender Is Deshacer : DeshacerToolStripMenuItem_Click(sender, e)
            Case sender Is Rehacer : RehacerToolStripMenuItem_Click(sender, e)
            Case sender Is Copiar : CopiarToolStripMenuItem_Click(sender, e)
            Case sender Is Pegar : PegarToolStripMenuItem_Click(sender, e)
            Case sender Is Cortar : CortarToolStripMenuItem_Click(sender, e)
            Case sender Is SeleccionarTodo : SeleccionarTodoToolStripMenuItem_Click(sender, e)
            Case sender Is Ejecutar : EjecutarToolStripMenuItem_Click(sender, e)
        End Select
    End Sub

    Private Sub RichTextBox3_TextChanged(sender As Object, e As EventArgs) Handles RichTextBox3.TextChanged

    End Sub

    Private Sub Label1_Click(sender As Object, e As EventArgs) Handles Label1.Click

    End Sub
End Class
