import os
import pandas as pd


class AnalizadorSintactico:
    def __init__(self):
        ruta_base = os.path.dirname(os.path.abspath(__file__))
        ruta_excel = os.path.join(ruta_base, 'data', 'tablaSintactica.xlsx')
        self.__tabla = pd.read_excel(ruta_excel, index_col=0)
        self.__tabla.index = self.__tabla.index.astype(str).str.strip()
        self.__tabla.columns = self.__tabla.columns.astype(str).str.strip()

        self.__terminales = [
            'id', 'num', 'int', 'float', 'char', '+', '-', '*', '/',
            '=', ',', ';', '(', ')', '$'
        ]
        self.__producciones = {
            'P1': ('P', 3), 'P2': ('P', 1),
            'P3': ('Tipo', 1), 'P4': ('Tipo', 1), 'P5': ('Tipo', 1),
            'P6': ('V', 3), 'P7': ('V', 2), 'P8': ('A', 4),
            'P9': ('Exp', 3), 'P10': ('Exp', 3), 'P11': ('Exp', 2),
            'P12': ('E', 3), 'P13': ('E', 3), 'P14': ('E', 0),
            'P15': ('Term', 2), 'P16': ('T', 3),
            'P17': ('T', 3), 'P18': ('T', 0),
            'P19': ('F', 1), 'P20': ('F', 1), 'P21': ('F', 3)
        }
        self.__tipos = {'int': 0, 'float': 1, 'char': 2}
        self.__tabla_operaciones = [
            [0, 1, -1],
            [1, 1, -1],
            [-1, -1, -1]
        ]
        self.__tabla_asignaciones = [
            [True, False, False],
            [True, True, False],
            [False, False, True]
        ]
        self.errores = []
        self.__reiniciar()

    def __reiniciar(self):
        self.__pila = ['$', 'I0']
        self.__actual = None
        self.__tabla_simbolos = {}
        self.__tipo_actual = None
        self.__en_declaracion = False
        self.__en_expresion = False
        self.__destino_asignacion = None
        self.__pila_semantica = []  # Tipos 0, 1, 2 o None (tipo inválido)
        self.__pila_operadores = []  # (operador, línea)
        self.__tipo_resultado = None
        self.__ultimo_token_expresion = None
        self.errores = []
        
        # --- ATRIBUTOS PARA CÓDIGO INTERMEDIO (TAC) ---
        self.codigo_intermedio = []
        self.__contador_temp = 0
        self.__pila_operandos = []

    def __nuevo_temp(self):
        self.__contador_temp += 1
        return f"v{self.__contador_temp}"

    def __agregarErrorSemantico(self, mensaje):
        # Solo se registra el primer error semántico.
        if not any(e.startswith('ERROR Semántico') for e in self.errores):
            self.errores.append(mensaje)

    
    def __registrarVariable(self, nombre, tipo, linea):

        if nombre in self.__tabla_simbolos:
            self.__agregarErrorSemantico(
                f'ERROR Semántico en línea {linea}: '
                f'identificador "{nombre}" ya declarado'
            )

        else:
            self.__tabla_simbolos[nombre] = tipo

            # Generar código intermedio de la declaración
            nombres_tipos = {
                0: "int",
                1: "float",
                2: "char"
            }

            tipo_nombre = nombres_tipos[tipo]

            self.codigo_intermedio.append(
                f"{tipo_nombre} {nombre};"
            )


    def __obtenerTipoNumero(self, valor):
        return 1 if '.' in valor or 'e' in valor.lower() else 0

    def __prioridad(self, operador):
        return {'+': 1, '-': 1, '*': 2, '/': 2,
                'u+': 3, 'u-': 3}.get(operador, 0)

    def __procesarOperador(self):
        operador, linea = self.__pila_operadores.pop()
        
        # --- MANEJOS DE OPERADORES UNARIOS ---
        if operador in ('u+', 'u-'):
            if not self.__pila_semantica:
                return
            tipo = self.__pila_semantica.pop()
            op1 = self.__pila_operandos.pop() if self.__pila_operandos else ""
            
            if tipo == 2:
                self.__agregarErrorSemantico(
                    f'ERROR Semántico en línea {linea}: '
                    f'operador unario "{operador[1]}" no compatible con char'
                )
                tipo = None
            
            # Generar código intermedio unario (ej: v1 = -a)
            temp = self.__nuevo_temp()
            simbolo_unario = operador[1]
            self.codigo_intermedio.append(f"{temp} = {simbolo_unario}{op1}")
            
            self.__pila_semantica.append(tipo)
            self.__pila_operandos.append(temp)
            return

        if len(self.__pila_semantica) < 2:
            return
            
        derecho_tipo = self.__pila_semantica.pop()
        izquierdo_tipo = self.__pila_semantica.pop()
        
        der_val = self.__pila_operandos.pop() if self.__pila_operandos else ""
        izq_val = self.__pila_operandos.pop() if self.__pila_operandos else ""

        if izquierdo_tipo is None or derecho_tipo is None:
            resultado = None
        else:
            resultado = self.__tabla_operaciones[izquierdo_tipo][derecho_tipo]
            if resultado == -1:
                self.__agregarErrorSemantico(
                    f'ERROR Semántico en línea {linea}: '
                    'tipos incompatibles en operación aritmética'
                )
                resultado = None
                
        # Generar código intermedio binario (ej: v2 = izq + der)
        temp = self.__nuevo_temp()
        self.codigo_intermedio.append(f"{temp} = {izq_val} {operador} {der_val}")
        
        self.__pila_semantica.append(resultado)
        self.__pila_operandos.append(temp)

    def __agregarOperador(self, operador, linea):
        # Los operadores de igual prioridad se procesan de izquierda a derecha.
        # El paréntesis de apertura separa los grupos.
        while self.__pila_operadores:
            anterior = self.__pila_operadores[-1][0]
            if anterior == '(' or self.__prioridad(anterior) < self.__prioridad(operador):
                break
            self.__procesarOperador()
        self.__pila_operadores.append((operador, linea))

    def __cerrarParentesis(self):
        while self.__pila_operadores and self.__pila_operadores[-1][0] != '(':
            self.__procesarOperador()
        if self.__pila_operadores and self.__pila_operadores[-1][0] == '(':
            self.__pila_operadores.pop()
        # Ejemplo: -(a+b). El unario queda pendiente hasta cerrar el grupo.
        if self.__pila_operadores and self.__pila_operadores[-1][0] in ('u+', 'u-'):
            self.__procesarOperador()

    def __terminarExpresion(self):
        while self.__pila_operadores:
            if self.__pila_operadores[-1][0] == '(':
                # El error de un paréntesis sin cerrar lo reporta el LR.
                break
            self.__procesarOperador()
        self.__tipo_resultado = (
            self.__pila_semantica[-1] if len(self.__pila_semantica) == 1 else None
        )
        self.__en_expresion = False

    def __procesarTokenSemantico(self, actual, valor, linea):
        # Se llama únicamente después de un desplazamiento LR válido.
        if actual == 'id' and self.__en_declaracion:
            self.__registrarVariable(valor, self.__tipo_actual, linea)
            return

        if actual == ';' and self.__en_declaracion:
            self.__en_declaracion = False
            self.__tipo_actual = None
            return

        if actual == 'id' and not self.__en_expresion:
            # Identificador del lado izquierdo de la asignación.
            self.__destino_asignacion = (valor, linea)
            return

        if actual == '=':
            self.__en_expresion = True
            self.__pila_semantica = []
            self.__pila_operadores = []
            self.__pila_operandos = []
            self.__tipo_resultado = None
            self.__ultimo_token_expresion = '='
            return

        if not self.__en_expresion:
            return

        if actual == 'id':
            if valor not in self.__tabla_simbolos:
                self.__agregarErrorSemantico(
                    f'ERROR Semántico en línea {linea}: '
                    f'identificador "{valor}" no declarado'
                )
                tipo = None
            else:
                tipo = self.__tabla_simbolos[valor]
            self.__pila_semantica.append(tipo)
            self.__pila_operandos.append(valor)

        elif actual == 'num':
            self.__pila_semantica.append(self.__obtenerTipoNumero(valor))
            self.__pila_operandos.append(valor)

        elif actual == '(':
            self.__pila_operadores.append(('(', linea))

        elif actual == ')':
            self.__cerrarParentesis()

        elif actual in ('+', '-', '*', '/'):
            # Signo al comienzo de Exp; el LR decide si la sintaxis es válida.
            es_unario = actual in ('+', '-') and self.__ultimo_token_expresion in ('=', '(')
            operador = 'u' + actual if es_unario else actual
            self.__agregarOperador(operador, linea)

        elif actual == ';':
            self.__terminarExpresion()

        self.__ultimo_token_expresion = actual

    def __comprobarAsignacion(self, nombre, tipo_expresion, linea):
        if nombre not in self.__tabla_simbolos:
            self.__agregarErrorSemantico(
                f'ERROR Semántico en línea {linea}: '
                f'identificador "{nombre}" no declarado'
            )
            return
        if tipo_expresion is None:
            return
        tipo_destino = self.__tabla_simbolos[nombre]
        if not self.__tabla_asignaciones[tipo_destino][tipo_expresion]:
            nombres = {0: 'int', 1: 'float', 2: 'char'}
            self.__agregarErrorSemantico(
                f'ERROR Semántico en línea {linea}: '
                f'no se puede asignar un valor de tipo '
                f'{nombres[tipo_expresion]} a "{nombre}" '
                f'de tipo {nombres[tipo_destino]}'
            )

    def __generarError(self, estado, actual, linea):
        esperados = []
        for terminal in self.__terminales:
            accion = self.__tabla.loc[estado, terminal]
            if pd.notna(accion):
                accion = str(accion).strip()
                if accion and not accion.startswith('ERROR'):
                    esperados.append(terminal)

        if not esperados:
            descripcion = f'símbolo inesperado "{actual}"'
        elif len(esperados) == 1:
            descripcion = f'se esperaba "{esperados[0]}" y se encontró "{actual}"'
        else:
            simbolos = ', '.join(f'"{x}"' for x in esperados[:-1])
            descripcion = f'se esperaba {simbolos} ó "{esperados[-1]}" y se encontró "{actual}"'
        return f'ERROR Sintáctico en línea {linea}: {descripcion}'

    def analisis(self, lexer):
        self.__reiniciar()
        self.__actual = lexer.siguienteToken()

        while True:
            estado = self.__pila[-1]
            actual, linea = self.__actual[:2]

            if actual not in self.__terminales or actual not in self.__tabla.columns:
                self.errores.append(self.__generarError(estado, actual, linea))
                break

            accion = self.__tabla.loc[estado, actual]
            if pd.isna(accion) or str(accion).strip() == '':
                self.errores.append(self.__generarError(estado, actual, linea))
                break
            accion = str(accion).strip()

            if accion.startswith('ERROR'):
                partes = accion.split(':', 1)
                descripcion = partes[1].strip() if len(partes) > 1 else f'símbolo inesperado "{actual}"'
                self.errores.append(f'ERROR Sintáctico en línea {linea}: {descripcion}')
                break

            if accion.startswith('I'):
                valor = self.__actual[2]
                self.__procesarTokenSemantico(actual, valor, linea)
                self.__pila.extend([actual, accion])
                self.__actual = lexer.siguienteToken()

            elif accion.startswith('P'):
                if accion == 'P0':
                    if actual == '$':
                        if not lexer.errores and not self.errores:
                            print('Cadena aceptada')
                    else:
                        self.errores.append(
                            f'ERROR Sintáctico en línea {linea}: aceptación inesperada'
                        )
                    break

                if accion not in self.__producciones:
                    self.errores.append(f'ERROR: producción {accion} no definida')
                    break

                no_terminal, cantidad = self.__producciones[accion]
                if accion in ('P3', 'P4', 'P5'):
                    self.__tipo_actual = {'P3': 0, 'P4': 1, 'P5': 2}[accion]
                    self.__en_declaracion = True

                # La pila sintáctica siempre reduce con las reglas LR originales.
                for _ in range(cantidad * 2):
                    self.__pila.pop()

                estado = self.__pila[-1]
                nuevo_estado = self.__tabla.loc[estado, no_terminal]
                if pd.isna(nuevo_estado) or str(nuevo_estado).strip() == '':
                    self.errores.append(
                        f'ERROR: no existe transición GOTO desde {estado} con {no_terminal}'
                    )
                    break
                nuevo_estado = str(nuevo_estado).strip()
                self.__pila.extend([no_terminal, nuevo_estado])

                # La asignación se valida al reconocer A → id = Exp ;
                if accion == 'P8' and self.__destino_asignacion is not None:
                    nombre, linea_id = self.__destino_asignacion
                    self.__comprobarAsignacion(nombre, self.__tipo_resultado, linea_id)
                    
                    # Emitir la asignación final al código intermedio
                    if self.__pila_operandos:
                        val_final = self.__pila_operandos.pop()
                        self.codigo_intermedio.append(f"{nombre} = {val_final}")
                    
                    self.__destino_asignacion = None

            else:
                self.errores.append(
                    f'ERROR Sintáctico en línea {linea}: acción no válida "{accion}"'
                )
                break