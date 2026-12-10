<Global.Microsoft.VisualBasic.CompilerServices.DesignerGenerated()>
Partial Class Form1
    Inherits System.Windows.Forms.Form

    'Form overrides dispose to clean up the component list.
    <System.Diagnostics.DebuggerNonUserCode()>
    Protected Overrides Sub Dispose(disposing As Boolean)
        Try
            If disposing AndAlso components IsNot Nothing Then
                components.Dispose()
            End If
        Finally
            MyBase.Dispose(disposing)
        End Try
    End Sub

    'Required by the Windows Form Designer
    Private components As System.ComponentModel.IContainer

    'NOTE: The following procedure is required by the Windows Form Designer
    'It can be modified using the Windows Form Designer.
    'Do not modify it using the code editor.
    <System.Diagnostics.DebuggerStepThrough()>
    Private Sub InitializeComponent()
        components = New ComponentModel.Container()
        Dim resources As System.ComponentModel.ComponentResourceManager = New System.ComponentModel.ComponentResourceManager(GetType(Form1))
        MenuStrip1 = New MenuStrip()
        ArchivoToolStripMenuItem = New ToolStripMenuItem()
        NuevoToolStripMenuItem = New ToolStripMenuItem()
        AbrirToolStripMenuItem = New ToolStripMenuItem()
        ToolStripSeparator1 = New ToolStripSeparator()
        GuardarToolStripMenuItem = New ToolStripMenuItem()
        GuardarComoToolStripMenuItem = New ToolStripMenuItem()
        ToolStripSeparator2 = New ToolStripSeparator()
        CerrarToolStripMenuItem = New ToolStripMenuItem()
        SalirToolStripMenuItem = New ToolStripMenuItem()
        EditarToolStripMenuItem = New ToolStripMenuItem()
        CopiarToolStripMenuItem = New ToolStripMenuItem()
        PegarToolStripMenuItem = New ToolStripMenuItem()
        CortarToolStripMenuItem = New ToolStripMenuItem()
        ToolStripSeparator4 = New ToolStripSeparator()
        SeleccionarTodoToolStripMenuItem = New ToolStripMenuItem()
        ToolStripSeparator3 = New ToolStripSeparator()
        DeshacerToolStripMenuItem = New ToolStripMenuItem()
        RehacerToolStripMenuItem = New ToolStripMenuItem()
        AnalizadorToolStripMenuItem = New ToolStripMenuItem()
        LèxicoToolStripMenuItem = New ToolStripMenuItem()
        SìntactoToolStripMenuItem = New ToolStripMenuItem()
        ToolStripSeparator5 = New ToolStripSeparator()
        EjecutarToolStripMenuItem = New ToolStripMenuItem()
        AyudaToolStripMenuItem = New ToolStripMenuItem()
        AcercaDeToolStripMenuItem = New ToolStripMenuItem()
        ToolStrip1 = New ToolStrip()
        Nuevo = New ToolStripButton()
        Abrir = New ToolStripButton()
        Guardar = New ToolStripButton()
        GuardarComo = New ToolStripButton()
        CerrarPestaña = New ToolStripButton()
        Deshacer = New ToolStripButton()
        Rehacer = New ToolStripButton()
        Copiar = New ToolStripButton()
        Pegar = New ToolStripButton()
        Cortar = New ToolStripButton()
        SeleccionarTodo = New ToolStripButton()
        Ejecutar = New ToolStripButton()
        SplitContainer1 = New SplitContainer()
        TabControl = New TabControl()
        SplitContainer2 = New SplitContainer()
        Panel1 = New Panel()
        RichTextBox2 = New RichTextBox()
        Label1 = New Label()
        Panel2 = New Panel()
        RichTextBox3 = New RichTextBox()
        Label2 = New Label()
        Panel3 = New Panel()
        Button1 = New Button()
        ToolTip1 = New ToolTip(components)
        MenuStrip1.SuspendLayout()
        ToolStrip1.SuspendLayout()
        CType(SplitContainer1, ComponentModel.ISupportInitialize).BeginInit()
        SplitContainer1.Panel1.SuspendLayout()
        SplitContainer1.Panel2.SuspendLayout()
        SplitContainer1.SuspendLayout()
        CType(SplitContainer2, ComponentModel.ISupportInitialize).BeginInit()
        SplitContainer2.Panel1.SuspendLayout()
        SplitContainer2.Panel2.SuspendLayout()
        SplitContainer2.SuspendLayout()
        Panel1.SuspendLayout()
        Panel2.SuspendLayout()
        Panel3.SuspendLayout()
        SuspendLayout()
        ' 
        ' MenuStrip1
        ' 
        MenuStrip1.BackColor = Color.FromArgb(CByte(231), CByte(158), CByte(10))
        MenuStrip1.ImageScalingSize = New Size(20, 20)
        MenuStrip1.Items.AddRange(New ToolStripItem() {ArchivoToolStripMenuItem, EditarToolStripMenuItem, AnalizadorToolStripMenuItem, AyudaToolStripMenuItem})
        MenuStrip1.Location = New Point(0, 0)
        MenuStrip1.Name = "MenuStrip1"
        MenuStrip1.Padding = New Padding(6, 3, 0, 3)
        MenuStrip1.Size = New Size(1032, 35)
        MenuStrip1.TabIndex = 0
        MenuStrip1.Text = "MenuStrip1"
        ' 
        ' ArchivoToolStripMenuItem
        ' 
        ArchivoToolStripMenuItem.DropDownItems.AddRange(New ToolStripItem() {NuevoToolStripMenuItem, AbrirToolStripMenuItem, ToolStripSeparator1, GuardarToolStripMenuItem, GuardarComoToolStripMenuItem, ToolStripSeparator2, CerrarToolStripMenuItem, SalirToolStripMenuItem})
        ArchivoToolStripMenuItem.Font = New Font("Segoe UI", 11.25F, FontStyle.Regular, GraphicsUnit.Point, CByte(0))
        ArchivoToolStripMenuItem.ForeColor = Color.Black
        ArchivoToolStripMenuItem.Name = "ArchivoToolStripMenuItem"
        ArchivoToolStripMenuItem.Size = New Size(90, 29)
        ArchivoToolStripMenuItem.Text = "Archivo"
        ' 
        ' NuevoToolStripMenuItem
        ' 
        NuevoToolStripMenuItem.Image = CType(resources.GetObject("NuevoToolStripMenuItem.Image"), Image)
        NuevoToolStripMenuItem.Name = "NuevoToolStripMenuItem"
        NuevoToolStripMenuItem.ShortcutKeys = Keys.Control Or Keys.N
        NuevoToolStripMenuItem.Size = New Size(395, 30)
        NuevoToolStripMenuItem.Text = "Nuevo"
        ' 
        ' AbrirToolStripMenuItem
        ' 
        AbrirToolStripMenuItem.Image = CType(resources.GetObject("AbrirToolStripMenuItem.Image"), Image)
        AbrirToolStripMenuItem.Name = "AbrirToolStripMenuItem"
        AbrirToolStripMenuItem.ShortcutKeys = Keys.Control Or Keys.O
        AbrirToolStripMenuItem.Size = New Size(395, 30)
        AbrirToolStripMenuItem.Text = "Abrir"
        ' 
        ' ToolStripSeparator1
        ' 
        ToolStripSeparator1.Name = "ToolStripSeparator1"
        ToolStripSeparator1.Size = New Size(392, 6)
        ' 
        ' GuardarToolStripMenuItem
        ' 
        GuardarToolStripMenuItem.Image = CType(resources.GetObject("GuardarToolStripMenuItem.Image"), Image)
        GuardarToolStripMenuItem.Name = "GuardarToolStripMenuItem"
        GuardarToolStripMenuItem.ShortcutKeys = Keys.Control Or Keys.S
        GuardarToolStripMenuItem.Size = New Size(395, 30)
        GuardarToolStripMenuItem.Text = "Guardar"
        ' 
        ' GuardarComoToolStripMenuItem
        ' 
        GuardarComoToolStripMenuItem.Image = CType(resources.GetObject("GuardarComoToolStripMenuItem.Image"), Image)
        GuardarComoToolStripMenuItem.Name = "GuardarComoToolStripMenuItem"
        GuardarComoToolStripMenuItem.ShortcutKeys = Keys.Control Or Keys.Shift Or Keys.S
        GuardarComoToolStripMenuItem.Size = New Size(395, 30)
        GuardarComoToolStripMenuItem.Text = "Guardar como"
        ' 
        ' ToolStripSeparator2
        ' 
        ToolStripSeparator2.Name = "ToolStripSeparator2"
        ToolStripSeparator2.Size = New Size(392, 6)
        ' 
        ' CerrarToolStripMenuItem
        ' 
        CerrarToolStripMenuItem.Image = CType(resources.GetObject("CerrarToolStripMenuItem.Image"), Image)
        CerrarToolStripMenuItem.Name = "CerrarToolStripMenuItem"
        CerrarToolStripMenuItem.ShortcutKeys = Keys.Control Or Keys.W
        CerrarToolStripMenuItem.Size = New Size(395, 30)
        CerrarToolStripMenuItem.Text = "Cerrar pestaña"
        ' 
        ' SalirToolStripMenuItem
        ' 
        SalirToolStripMenuItem.Name = "SalirToolStripMenuItem"
        SalirToolStripMenuItem.ShortcutKeys = Keys.Alt Or Keys.F4
        SalirToolStripMenuItem.Size = New Size(395, 30)
        SalirToolStripMenuItem.Text = "Salir"
        ' 
        ' EditarToolStripMenuItem
        ' 
        EditarToolStripMenuItem.DropDownItems.AddRange(New ToolStripItem() {CopiarToolStripMenuItem, PegarToolStripMenuItem, CortarToolStripMenuItem, ToolStripSeparator4, SeleccionarTodoToolStripMenuItem, ToolStripSeparator3, DeshacerToolStripMenuItem, RehacerToolStripMenuItem})
        EditarToolStripMenuItem.Font = New Font("Segoe UI", 11.25F, FontStyle.Regular, GraphicsUnit.Point, CByte(0))
        EditarToolStripMenuItem.ForeColor = Color.Black
        EditarToolStripMenuItem.Name = "EditarToolStripMenuItem"
        EditarToolStripMenuItem.Size = New Size(75, 29)
        EditarToolStripMenuItem.Text = "Editar"
        ' 
        ' CopiarToolStripMenuItem
        ' 
        CopiarToolStripMenuItem.Image = CType(resources.GetObject("CopiarToolStripMenuItem.Image"), Image)
        CopiarToolStripMenuItem.Name = "CopiarToolStripMenuItem"
        CopiarToolStripMenuItem.ShortcutKeys = Keys.Control Or Keys.C
        CopiarToolStripMenuItem.Size = New Size(306, 30)
        CopiarToolStripMenuItem.Text = "Copiar"
        ' 
        ' PegarToolStripMenuItem
        ' 
        PegarToolStripMenuItem.Image = CType(resources.GetObject("PegarToolStripMenuItem.Image"), Image)
        PegarToolStripMenuItem.Name = "PegarToolStripMenuItem"
        PegarToolStripMenuItem.ShortcutKeys = Keys.Control Or Keys.V
        PegarToolStripMenuItem.Size = New Size(306, 30)
        PegarToolStripMenuItem.Text = "Pegar"
        ' 
        ' CortarToolStripMenuItem
        ' 
        CortarToolStripMenuItem.Image = CType(resources.GetObject("CortarToolStripMenuItem.Image"), Image)
        CortarToolStripMenuItem.Name = "CortarToolStripMenuItem"
        CortarToolStripMenuItem.ShortcutKeys = Keys.Control Or Keys.X
        CortarToolStripMenuItem.Size = New Size(306, 30)
        CortarToolStripMenuItem.Text = "Cortar"
        ' 
        ' ToolStripSeparator4
        ' 
        ToolStripSeparator4.Name = "ToolStripSeparator4"
        ToolStripSeparator4.Size = New Size(303, 6)
        ' 
        ' SeleccionarTodoToolStripMenuItem
        ' 
        SeleccionarTodoToolStripMenuItem.Image = CType(resources.GetObject("SeleccionarTodoToolStripMenuItem.Image"), Image)
        SeleccionarTodoToolStripMenuItem.Name = "SeleccionarTodoToolStripMenuItem"
        SeleccionarTodoToolStripMenuItem.ShortcutKeys = Keys.Control Or Keys.A
        SeleccionarTodoToolStripMenuItem.Size = New Size(306, 30)
        SeleccionarTodoToolStripMenuItem.Text = "Seleccionar todo"
        ' 
        ' ToolStripSeparator3
        ' 
        ToolStripSeparator3.Name = "ToolStripSeparator3"
        ToolStripSeparator3.Size = New Size(303, 6)
        ' 
        ' DeshacerToolStripMenuItem
        ' 
        DeshacerToolStripMenuItem.Image = CType(resources.GetObject("DeshacerToolStripMenuItem.Image"), Image)
        DeshacerToolStripMenuItem.Name = "DeshacerToolStripMenuItem"
        DeshacerToolStripMenuItem.ShortcutKeys = Keys.Control Or Keys.Z
        DeshacerToolStripMenuItem.Size = New Size(306, 30)
        DeshacerToolStripMenuItem.Text = "Deshacer"
        ' 
        ' RehacerToolStripMenuItem
        ' 
        RehacerToolStripMenuItem.Image = CType(resources.GetObject("RehacerToolStripMenuItem.Image"), Image)
        RehacerToolStripMenuItem.Name = "RehacerToolStripMenuItem"
        RehacerToolStripMenuItem.ShortcutKeys = Keys.Control Or Keys.Y
        RehacerToolStripMenuItem.Size = New Size(306, 30)
        RehacerToolStripMenuItem.Text = "Rehacer"
        ' 
        ' AnalizadorToolStripMenuItem
        ' 
        AnalizadorToolStripMenuItem.DropDownItems.AddRange(New ToolStripItem() {LèxicoToolStripMenuItem, SìntactoToolStripMenuItem, ToolStripSeparator5, EjecutarToolStripMenuItem})
        AnalizadorToolStripMenuItem.Font = New Font("Segoe UI", 11.25F)
        AnalizadorToolStripMenuItem.ForeColor = Color.Black
        AnalizadorToolStripMenuItem.Name = "AnalizadorToolStripMenuItem"
        AnalizadorToolStripMenuItem.Size = New Size(117, 29)
        AnalizadorToolStripMenuItem.Text = "Analizador"
        ' 
        ' LèxicoToolStripMenuItem
        ' 
        LèxicoToolStripMenuItem.Name = "LèxicoToolStripMenuItem"
        LèxicoToolStripMenuItem.Size = New Size(180, 30)
        LèxicoToolStripMenuItem.Text = "Léxico"
        ' 
        ' SìntactoToolStripMenuItem
        ' 
        SìntactoToolStripMenuItem.Name = "SìntactoToolStripMenuItem"
        SìntactoToolStripMenuItem.Size = New Size(180, 30)
        SìntactoToolStripMenuItem.Text = "Sintáctico"
        ' 
        ' ToolStripSeparator5
        ' 
        ToolStripSeparator5.Name = "ToolStripSeparator5"
        ToolStripSeparator5.Size = New Size(177, 6)
        ' 
        ' EjecutarToolStripMenuItem
        ' 
        EjecutarToolStripMenuItem.Image = CType(resources.GetObject("EjecutarToolStripMenuItem.Image"), Image)
        EjecutarToolStripMenuItem.Name = "EjecutarToolStripMenuItem"
        EjecutarToolStripMenuItem.Size = New Size(180, 30)
        EjecutarToolStripMenuItem.Text = "Analizar"
        ' 
        ' AyudaToolStripMenuItem
        ' 
        AyudaToolStripMenuItem.DropDownItems.AddRange(New ToolStripItem() {AcercaDeToolStripMenuItem})
        AyudaToolStripMenuItem.Font = New Font("Segoe UI", 11.25F)
        AyudaToolStripMenuItem.Name = "AyudaToolStripMenuItem"
        AyudaToolStripMenuItem.Size = New Size(79, 29)
        AyudaToolStripMenuItem.Text = "Ayuda"
        ' 
        ' AcercaDeToolStripMenuItem
        ' 
        AcercaDeToolStripMenuItem.Image = CType(resources.GetObject("AcercaDeToolStripMenuItem.Image"), Image)
        AcercaDeToolStripMenuItem.Name = "AcercaDeToolStripMenuItem"
        AcercaDeToolStripMenuItem.Size = New Size(181, 30)
        AcercaDeToolStripMenuItem.Text = "Acerca de"
        ' 
        ' ToolStrip1
        ' 
        ToolStrip1.GripStyle = ToolStripGripStyle.Hidden
        ToolStrip1.ImageScalingSize = New Size(25, 25)
        ToolStrip1.Items.AddRange(New ToolStripItem() {Nuevo, Abrir, Guardar, GuardarComo, CerrarPestaña, Deshacer, Rehacer, Copiar, Pegar, Cortar, SeleccionarTodo, Ejecutar})
        ToolStrip1.Location = New Point(0, 35)
        ToolStrip1.Name = "ToolStrip1"
        ToolStrip1.Padding = New Padding(15, 3, 1, 3)
        ToolStrip1.Size = New Size(1032, 38)
        ToolStrip1.TabIndex = 3
        ToolStrip1.Text = "ToolStrip1"
        ' 
        ' Nuevo
        ' 
        Nuevo.DisplayStyle = ToolStripItemDisplayStyle.Image
        Nuevo.Image = CType(resources.GetObject("Nuevo.Image"), Image)
        Nuevo.ImageTransparentColor = Color.Magenta
        Nuevo.Name = "Nuevo"
        Nuevo.Padding = New Padding(10, 0, 0, 0)
        Nuevo.Size = New Size(39, 29)
        Nuevo.Text = "Nuevo archivo"
        ' 
        ' Abrir
        ' 
        Abrir.DisplayStyle = ToolStripItemDisplayStyle.Image
        Abrir.Image = CType(resources.GetObject("Abrir.Image"), Image)
        Abrir.ImageTransparentColor = Color.Magenta
        Abrir.Name = "Abrir"
        Abrir.Padding = New Padding(10, 0, 0, 0)
        Abrir.Size = New Size(39, 29)
        Abrir.Text = "Abrir archivo"
        ' 
        ' Guardar
        ' 
        Guardar.DisplayStyle = ToolStripItemDisplayStyle.Image
        Guardar.Image = CType(resources.GetObject("Guardar.Image"), Image)
        Guardar.ImageTransparentColor = Color.Magenta
        Guardar.Name = "Guardar"
        Guardar.Padding = New Padding(10, 0, 0, 0)
        Guardar.Size = New Size(39, 29)
        Guardar.Text = "Guardar"
        ' 
        ' GuardarComo
        ' 
        GuardarComo.DisplayStyle = ToolStripItemDisplayStyle.Image
        GuardarComo.Image = CType(resources.GetObject("GuardarComo.Image"), Image)
        GuardarComo.ImageTransparentColor = Color.Magenta
        GuardarComo.Name = "GuardarComo"
        GuardarComo.Padding = New Padding(10, 0, 0, 0)
        GuardarComo.Size = New Size(39, 29)
        GuardarComo.Text = "Guardar como"
        ' 
        ' CerrarPestaña
        ' 
        CerrarPestaña.DisplayStyle = ToolStripItemDisplayStyle.Image
        CerrarPestaña.Image = CType(resources.GetObject("CerrarPestaña.Image"), Image)
        CerrarPestaña.ImageTransparentColor = Color.Magenta
        CerrarPestaña.Name = "CerrarPestaña"
        CerrarPestaña.Padding = New Padding(10, 0, 0, 0)
        CerrarPestaña.Size = New Size(39, 29)
        CerrarPestaña.Text = "Cerrar pestaña"
        ' 
        ' Deshacer
        ' 
        Deshacer.DisplayStyle = ToolStripItemDisplayStyle.Image
        Deshacer.Image = CType(resources.GetObject("Deshacer.Image"), Image)
        Deshacer.ImageTransparentColor = Color.Magenta
        Deshacer.Name = "Deshacer"
        Deshacer.Padding = New Padding(10, 0, 0, 0)
        Deshacer.Size = New Size(39, 29)
        Deshacer.Text = "Deshacer"
        ' 
        ' Rehacer
        ' 
        Rehacer.DisplayStyle = ToolStripItemDisplayStyle.Image
        Rehacer.Image = CType(resources.GetObject("Rehacer.Image"), Image)
        Rehacer.ImageTransparentColor = Color.Magenta
        Rehacer.Name = "Rehacer"
        Rehacer.Padding = New Padding(10, 0, 0, 0)
        Rehacer.Size = New Size(39, 29)
        Rehacer.Text = "Rehacer"
        ' 
        ' Copiar
        ' 
        Copiar.DisplayStyle = ToolStripItemDisplayStyle.Image
        Copiar.Image = CType(resources.GetObject("Copiar.Image"), Image)
        Copiar.ImageTransparentColor = Color.Magenta
        Copiar.Name = "Copiar"
        Copiar.Padding = New Padding(10, 0, 0, 0)
        Copiar.Size = New Size(39, 29)
        Copiar.Text = "Copiar"
        ' 
        ' Pegar
        ' 
        Pegar.DisplayStyle = ToolStripItemDisplayStyle.Image
        Pegar.Image = CType(resources.GetObject("Pegar.Image"), Image)
        Pegar.ImageTransparentColor = Color.Magenta
        Pegar.Name = "Pegar"
        Pegar.Padding = New Padding(10, 0, 0, 0)
        Pegar.Size = New Size(39, 29)
        Pegar.Text = "Pegar"
        ' 
        ' Cortar
        ' 
        Cortar.DisplayStyle = ToolStripItemDisplayStyle.Image
        Cortar.Image = CType(resources.GetObject("Cortar.Image"), Image)
        Cortar.ImageTransparentColor = Color.Magenta
        Cortar.Name = "Cortar"
        Cortar.Padding = New Padding(10, 0, 0, 0)
        Cortar.Size = New Size(39, 29)
        Cortar.Text = "Cortar"
        ' 
        ' SeleccionarTodo
        ' 
        SeleccionarTodo.DisplayStyle = ToolStripItemDisplayStyle.Image
        SeleccionarTodo.Image = CType(resources.GetObject("SeleccionarTodo.Image"), Image)
        SeleccionarTodo.ImageTransparentColor = Color.Magenta
        SeleccionarTodo.Name = "SeleccionarTodo"
        SeleccionarTodo.Padding = New Padding(10, 0, 0, 0)
        SeleccionarTodo.Size = New Size(39, 29)
        SeleccionarTodo.Text = "Seleccionar todo"
        ' 
        ' Ejecutar
        ' 
        Ejecutar.DisplayStyle = ToolStripItemDisplayStyle.Image
        Ejecutar.Image = CType(resources.GetObject("Ejecutar.Image"), Image)
        Ejecutar.ImageTransparentColor = Color.Magenta
        Ejecutar.Name = "Ejecutar"
        Ejecutar.Padding = New Padding(10, 0, 0, 0)
        Ejecutar.Size = New Size(39, 29)
        Ejecutar.Text = "Analizar"
        ' 
        ' SplitContainer1
        ' 
        SplitContainer1.BackColor = Color.Gainsboro
        SplitContainer1.Dock = DockStyle.Fill
        SplitContainer1.Location = New Point(0, 73)
        SplitContainer1.Name = "SplitContainer1"
        ' 
        ' SplitContainer1.Panel1
        ' 
        SplitContainer1.Panel1.Controls.Add(TabControl)
        SplitContainer1.Panel1.Padding = New Padding(10, 11, 10, 11)
        ' 
        ' SplitContainer1.Panel2
        ' 
        SplitContainer1.Panel2.Controls.Add(SplitContainer2)
        SplitContainer1.Panel2.Padding = New Padding(21, 20, 21, 20)
        SplitContainer1.Size = New Size(1032, 580)
        SplitContainer1.SplitterDistance = 512
        SplitContainer1.SplitterWidth = 8
        SplitContainer1.TabIndex = 5
        ' 
        ' TabControl
        ' 
        TabControl.Dock = DockStyle.Fill
        TabControl.Font = New Font("Segoe UI", 11.25F)
        TabControl.Location = New Point(10, 11)
        TabControl.Name = "TabControl"
        TabControl.SelectedIndex = 0
        TabControl.ShowToolTips = True
        TabControl.Size = New Size(492, 558)
        TabControl.TabIndex = 2
        ' 
        ' SplitContainer2
        ' 
        SplitContainer2.Dock = DockStyle.Fill
        SplitContainer2.Location = New Point(21, 20)
        SplitContainer2.Name = "SplitContainer2"
        SplitContainer2.Orientation = Orientation.Horizontal
        ' 
        ' SplitContainer2.Panel1
        ' 
        SplitContainer2.Panel1.Controls.Add(Panel1)
        SplitContainer2.Panel1.Padding = New Padding(11, 10, 11, 10)
        ' 
        ' SplitContainer2.Panel2
        ' 
        SplitContainer2.Panel2.Controls.Add(Panel2)
        SplitContainer2.Panel2.Padding = New Padding(11, 10, 11, 10)
        SplitContainer2.Size = New Size(470, 540)
        SplitContainer2.SplitterDistance = 261
        SplitContainer2.TabIndex = 0
        ' 
        ' Panel1
        ' 
        Panel1.Controls.Add(RichTextBox2)
        Panel1.Controls.Add(Label1)
        Panel1.Dock = DockStyle.Fill
        Panel1.Location = New Point(11, 10)
        Panel1.Name = "Panel1"
        Panel1.Padding = New Padding(10, 11, 10, 11)
        Panel1.Size = New Size(448, 241)
        Panel1.TabIndex = 0
        ' 
        ' RichTextBox2
        ' 
        RichTextBox2.BackColor = Color.Black
        RichTextBox2.BorderStyle = BorderStyle.None
        RichTextBox2.Dock = DockStyle.Fill
        RichTextBox2.Font = New Font("Segoe UI", 10.8F, FontStyle.Regular, GraphicsUnit.Point, CByte(0))
        RichTextBox2.ForeColor = Color.White
        RichTextBox2.Location = New Point(10, 42)
        RichTextBox2.Margin = New Padding(10)
        RichTextBox2.Name = "RichTextBox2"
        RichTextBox2.ReadOnly = True
        RichTextBox2.Size = New Size(428, 188)
        RichTextBox2.TabIndex = 1
        RichTextBox2.Text = ""
        ' 
        ' Label1
        ' 
        Label1.Dock = DockStyle.Top
        Label1.Font = New Font("Segoe UI", 12F, FontStyle.Regular, GraphicsUnit.Point, CByte(0))
        Label1.Location = New Point(10, 11)
        Label1.Name = "Label1"
        Label1.Size = New Size(428, 31)
        Label1.TabIndex = 0
        Label1.Text = "Análisis Léxico"
        Label1.TextAlign = ContentAlignment.MiddleCenter
        ' 
        ' Panel2
        ' 
        Panel2.Controls.Add(RichTextBox3)
        Panel2.Controls.Add(Label2)
        Panel2.Dock = DockStyle.Fill
        Panel2.Location = New Point(11, 10)
        Panel2.Name = "Panel2"
        Panel2.Padding = New Padding(10, 11, 10, 11)
        Panel2.Size = New Size(448, 255)
        Panel2.TabIndex = 0
        ' 
        ' RichTextBox3
        ' 
        RichTextBox3.BackColor = Color.Black
        RichTextBox3.BorderStyle = BorderStyle.None
        RichTextBox3.Dock = DockStyle.Fill
        RichTextBox3.ForeColor = Color.White
        RichTextBox3.Location = New Point(10, 42)
        RichTextBox3.Margin = New Padding(10)
        RichTextBox3.Name = "RichTextBox3"
        RichTextBox3.ReadOnly = True
        RichTextBox3.Size = New Size(428, 202)
        RichTextBox3.TabIndex = 1
        RichTextBox3.Text = ""
        ' 
        ' Label2
        ' 
        Label2.Dock = DockStyle.Top
        Label2.Font = New Font("Segoe UI", 12F, FontStyle.Regular, GraphicsUnit.Point, CByte(0))
        Label2.Location = New Point(10, 11)
        Label2.Name = "Label2"
        Label2.Size = New Size(428, 31)
        Label2.TabIndex = 0
        Label2.Text = "Análisis Sintáctico"
        Label2.TextAlign = ContentAlignment.MiddleCenter
        ' 
        ' Panel3
        ' 
        Panel3.BackColor = Color.FromArgb(CByte(19), CByte(45), CByte(70))
        Panel3.Controls.Add(Button1)
        Panel3.Dock = DockStyle.Right
        Panel3.Location = New Point(1032, 0)
        Panel3.Name = "Panel3"
        Panel3.Size = New Size(46, 653)
        Panel3.TabIndex = 1
        ' 
        ' Button1
        ' 
        Button1.BackColor = Color.FromArgb(CByte(19), CByte(45), CByte(70))
        Button1.BackgroundImageLayout = ImageLayout.Zoom
        Button1.FlatStyle = FlatStyle.Flat
        Button1.Font = New Font("Segoe UI", 13.8F, FontStyle.Regular, GraphicsUnit.Point, CByte(0))
        Button1.ForeColor = Color.White
        Button1.Location = New Point(4, 73)
        Button1.Name = "Button1"
        Button1.Size = New Size(36, 47)
        Button1.TabIndex = 0
        Button1.Text = "A"
        ToolTip1.SetToolTip(Button1, "Análisis")
        Button1.UseVisualStyleBackColor = False
        ' 
        ' Form1
        ' 
        AutoScaleDimensions = New SizeF(8F, 20F)
        AutoScaleMode = AutoScaleMode.Font
        BackColor = Color.White
        ClientSize = New Size(1078, 653)
        Controls.Add(SplitContainer1)
        Controls.Add(ToolStrip1)
        Controls.Add(MenuStrip1)
        Controls.Add(Panel3)
        Icon = CType(resources.GetObject("$this.Icon"), Icon)
        MainMenuStrip = MenuStrip1
        MinimumSize = New Size(800, 595)
        Name = "Form1"
        StartPosition = FormStartPosition.CenterScreen
        Text = "XaviCompiler"
        MenuStrip1.ResumeLayout(False)
        MenuStrip1.PerformLayout()
        ToolStrip1.ResumeLayout(False)
        ToolStrip1.PerformLayout()
        SplitContainer1.Panel1.ResumeLayout(False)
        SplitContainer1.Panel2.ResumeLayout(False)
        CType(SplitContainer1, ComponentModel.ISupportInitialize).EndInit()
        SplitContainer1.ResumeLayout(False)
        SplitContainer2.Panel1.ResumeLayout(False)
        SplitContainer2.Panel2.ResumeLayout(False)
        CType(SplitContainer2, ComponentModel.ISupportInitialize).EndInit()
        SplitContainer2.ResumeLayout(False)
        Panel1.ResumeLayout(False)
        Panel2.ResumeLayout(False)
        Panel3.ResumeLayout(False)
        ResumeLayout(False)
        PerformLayout()
    End Sub

    Friend WithEvents MenuStrip1 As MenuStrip
    Friend WithEvents ArchivoToolStripMenuItem As ToolStripMenuItem
    Friend WithEvents NuevoToolStripMenuItem As ToolStripMenuItem
    Friend WithEvents AbrirToolStripMenuItem As ToolStripMenuItem
    Friend WithEvents GuardarToolStripMenuItem As ToolStripMenuItem
    Friend WithEvents GuardarComoToolStripMenuItem As ToolStripMenuItem
    Friend WithEvents CerrarToolStripMenuItem As ToolStripMenuItem
    Friend WithEvents EditarToolStripMenuItem As ToolStripMenuItem
    Friend WithEvents CopiarToolStripMenuItem As ToolStripMenuItem
    Friend WithEvents PegarToolStripMenuItem As ToolStripMenuItem
    Friend WithEvents CortarToolStripMenuItem As ToolStripMenuItem
    Friend WithEvents SeleccionarTodoToolStripMenuItem As ToolStripMenuItem
    Friend WithEvents DeshacerToolStripMenuItem As ToolStripMenuItem
    Friend WithEvents RehacerToolStripMenuItem As ToolStripMenuItem
    Friend WithEvents AnalizadorToolStripMenuItem As ToolStripMenuItem
    Friend WithEvents LèxicoToolStripMenuItem As ToolStripMenuItem
    Friend WithEvents SìntactoToolStripMenuItem As ToolStripMenuItem
    Friend WithEvents EjecutarToolStripMenuItem As ToolStripMenuItem
    Friend WithEvents ToolStrip1 As ToolStrip
    Friend WithEvents SplitContainer1 As SplitContainer
    Friend WithEvents TabControl As TabControl
    Friend WithEvents SplitContainer2 As SplitContainer
    Friend WithEvents Panel1 As Panel
    Friend WithEvents RichTextBox2 As RichTextBox
    Friend WithEvents Label1 As Label
    Friend WithEvents Panel2 As Panel
    Friend WithEvents RichTextBox3 As RichTextBox
    Friend WithEvents Label2 As Label
    Friend WithEvents Nuevo As ToolStripButton
    Friend WithEvents Abrir As ToolStripButton
    Friend WithEvents Guardar As ToolStripButton
    Friend WithEvents Deshacer As ToolStripButton
    Friend WithEvents Rehacer As ToolStripButton
    Friend WithEvents Copiar As ToolStripButton
    Friend WithEvents Pegar As ToolStripButton
    Friend WithEvents Cortar As ToolStripButton
    Friend WithEvents Ejecutar As ToolStripButton
    Friend WithEvents Panel3 As Panel
    Friend WithEvents Button1 As Button
    Friend WithEvents ToolTip1 As ToolTip
    Friend WithEvents AyudaToolStripMenuItem As ToolStripMenuItem
    Friend WithEvents AcercaDeToolStripMenuItem As ToolStripMenuItem
    Friend WithEvents ToolStripSeparator1 As ToolStripSeparator
    Friend WithEvents ToolStripSeparator2 As ToolStripSeparator
    Friend WithEvents ToolStripSeparator4 As ToolStripSeparator
    Friend WithEvents ToolStripSeparator3 As ToolStripSeparator
    Friend WithEvents ToolStripSeparator5 As ToolStripSeparator
    Friend WithEvents GuardarComo As ToolStripButton
    Friend WithEvents CerrarPestaña As ToolStripButton
    Friend WithEvents SeleccionarTodo As ToolStripButton
    Friend WithEvents SalirToolStripMenuItem As ToolStripMenuItem

End Class
