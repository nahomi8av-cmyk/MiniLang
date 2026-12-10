"""Analizador SLR de MiniLang: sintaxis, semántica, TAC y generación de C.

Requiere: pandas, openpyxl y data/tablaSintactica.xlsx.
La tabla debe usar estados I0...I94, acciones I#, P# y GOTO I#.
P0 es aceptación; P1-P46 son las producciones acordadas.
"""
import os
import re
import pandas as pd


class AnalizadorSintactico:
    def __init__(self):
        base = os.path.dirname(os.path.abspath(__file__))
        ruta_excel = os.path.join(base, 'data', 'tablaSintactica.xlsx')
        self.__tabla = pd.read_excel(ruta_excel, index_col=0)
        self.__tabla.index = self.__tabla.index.astype(str).str.strip()
        self.__tabla.columns = self.__tabla.columns.astype(str).str.strip()

        self.__terminales = [
            'int', 'float', 'char', 'id', 'num', 'lit_char', 'lit_string',
            'read', 'print', 'switch', 'case', 'default', 'break', 'do',
            'while', '+', '-', '*', '/', '=', '<', '>', '<=', '>=',
            '==', '!=', '(', ')', '{', '}', ',', ';', ':', '$'
        ]
        # (No terminal, lado derecho). El orden corresponde a P1-P46.
        reglas = [
            ('Programa', 'Declaraciones Sentencias'),
            ('Declaraciones', 'Declaraciones Declaracion'),
            ('Declaraciones', 'Declaracion'),
            ('Declaracion', 'Tipo ListaIds ;'),
            ('Tipo', 'int'), ('Tipo', 'float'), ('Tipo', 'char'),
            ('ListaIds', 'ListaIds , id'), ('ListaIds', 'id'),
            ('Sentencias', 'Sentencias Sentencia'), ('Sentencias', 'Sentencia'),
            ('Sentencia', 'Asignacion'), ('Sentencia', 'Entrada'),
            ('Sentencia', 'Salida'), ('Sentencia', 'Seleccion'),
            ('Sentencia', 'Iteracion'),
            ('Asignacion', 'id = Exp ;'),
            ('Entrada', 'read ( id ) ;'),
            ('Salida', 'print ( Contenido ) ;'),
            ('Contenido', 'Exp'), ('Contenido', 'lit_string'),
            ('Seleccion', 'switch ( id ) { Casos CasoDefault }'),
            ('Casos', 'Casos Caso'), ('Casos', 'Caso'),
            ('Caso', 'case num : Sentencias break ;'),
            ('CasoDefault', 'default : Sentencias'),
            ('Iteracion', 'do { Sentencias } while ( Condicion ) ;'),
            ('Condicion', 'Exp Relacional Exp'),
            ('Relacional', '<'), ('Relacional', '>'),
            ('Relacional', '<='), ('Relacional', '>='),
            ('Relacional', '=='), ('Relacional', '!='),
            ('Exp', 'Exp + Term'), ('Exp', 'Exp - Term'), ('Exp', 'Term'),
            ('Term', 'Term * Factor'), ('Term', 'Term / Factor'),
            ('Term', 'Factor'),
            ('Factor', '( Exp )'), ('Factor', '- Factor'),
            ('Factor', '+ Factor'), ('Factor', 'id'),
            ('Factor', 'num'), ('Factor', 'lit_char')
        ]
        self.__producciones = {
            f'P{i}': (lhs, rhs.split()) for i, (lhs, rhs) in enumerate(reglas, 1)
        }
        self.__tipos = {'int': 0, 'float': 1, 'char': 2}
        self.__tabla_operaciones = [
            [0, 1, -1], [1, 1, -1], [-1, -1, -1]
        ]
        self.__tabla_asignaciones = [
            [True, False, False], [True, True, False], [False, False, True]
        ]
        self.__reiniciar()

    def __reiniciar(self):
        self.__pila = ['$', 'I0']
        self.__valores = []   # Valores/árboles sintácticos junto a los símbolos LR
        self.__tabla_simbolos = {}
        self.__contador_temp = 0
        self.__contador_etiquetas = 0
        self.codigo_intermedio = []
        self.__tipos_temporales = {}
        self.errores = []
        self.__aceptado = False
        self.programa_validado = None
        self.codigo_c = ""
        self.archivo_codigo_c = None

    def __error_semantico(self, linea, mensaje):
        if not any(e.startswith('ERROR Semántico') for e in self.errores):
            self.errores.append(f'ERROR Semántico en línea {linea}: {mensaje}')

    @staticmethod
    def __linea(nodo):
        if isinstance(nodo, tuple):
            if nodo and nodo[0] == 'tok':
                return nodo[3]
            if len(nodo) >= 2 and isinstance(nodo[-1], int):
                return nodo[-1]
        return 1

    def __atributo(self, produccion, v):
        """Construye atributos semánticos tras una reducción LR válida."""
        p = int(produccion[1:])
        if p == 1: return ('programa', v[0], v[1])
        if p == 2: return v[0] + [v[1]]
        if p == 3: return [v[0]]
        if p == 4: return ('declaracion', v[0], v[1], self.__linea(v[0]))
        if p in (5, 6, 7): return ('tipo', v[0][2], v[0][3])
        if p == 8: return v[0] + [(v[2][2], v[2][3])]
        if p == 9: return [(v[0][2], v[0][3])]
        if p == 10: return v[0] + [v[1]]
        if p == 11: return [v[0]]
        if 12 <= p <= 16: return v[0]
        if p == 17: return ('asignacion', v[0][2], v[2], v[0][3])
        if p == 18: return ('entrada', v[2][2], v[0][3])
        if p == 19: return ('salida', v[2], v[0][3])
        if p == 20: return v[0]
        if p == 21: return ('string', v[0][2], v[0][3])
        if p == 22: return ('seleccion', v[2][2], v[5], v[6], v[0][3])
        if p == 23: return v[0] + [v[1]]
        if p == 24: return [v[0]]
        if p == 25: return ('caso', v[1][2], v[3], v[0][3])
        if p == 26: return v[2]
        if p == 27: return ('iteracion', v[2], v[6], v[0][3])
        if p == 28: return ('condicion', v[0], v[1], v[2], self.__linea(v[0]))
        if 29 <= p <= 34: return v[0][2]
        if p in (35, 36, 38, 39):
            return ('binaria', v[1][2], v[0], v[2], self.__linea(v[0]))
        if p in (37, 40, 41): return v[1] if p == 41 else v[0]
        if p in (42, 43): return ('unaria', v[0][2], v[1], v[0][3])
        if p == 44: return ('identificador', v[0][2], v[0][3])
        if p == 45: return ('numero', v[0][2], v[0][3])
        if p == 46: return ('caracter', v[0][2], v[0][3])
        raise ValueError(f'Atributo no implementado para {produccion}')

    def __nuevo_temp(self):
        while True:
            self.__contador_temp += 1
            nombre = f'_t{self.__contador_temp}'
            if nombre not in self.__tabla_simbolos:
                return nombre

    def __nueva_etiqueta(self):
        self.__contador_etiquetas += 1
        return f'L{self.__contador_etiquetas}'

    def __registrar_declaraciones(self, declaraciones):
        for declaracion in declaraciones:
            _, tipo_nodo, variables, _ = declaracion
            tipo_nombre = tipo_nodo[1]
            tipo = self.__tipos[tipo_nombre]
            for nombre, linea in variables:
                if nombre in self.__tabla_simbolos:
                    self.__error_semantico(linea, f'identificador "{nombre}" ya declarado')
                    continue
                self.__tabla_simbolos[nombre] = tipo
                self.codigo_intermedio.append(f'{tipo_nombre} {nombre};')

    def __tipo_identificador(self, nombre, linea):
        if nombre not in self.__tabla_simbolos:
            self.__error_semantico(linea, f'identificador "{nombre}" no declarado')
            return None
        return self.__tabla_simbolos[nombre]

    def __expresion(self, nodo):
        """Devuelve (tipo, lugar), emitiendo TAC respetando el árbol LR."""
        clase = nodo[0]
        if clase == 'identificador':
            return self.__tipo_identificador(nodo[1], nodo[2]), nodo[1]
        if clase == 'numero':
            valor = nodo[1]
            tipo = 1 if '.' in valor or 'e' in valor.lower() else 0
            return tipo, valor
        if clase == 'caracter':
            return 2, nodo[1]
        if clase == 'string':
            return 'string', nodo[1]
        if clase == 'unaria':
            _, op, hijo, linea = nodo
            tipo, lugar = self.__expresion(hijo)
            if tipo == 2:
                self.__error_semantico(linea, f'operador unario "{op}" no compatible con char')
                tipo = None
            temp = self.__nuevo_temp()
            self.codigo_intermedio.append(f'{temp} = {op}{lugar}')
            self.__tipos_temporales[temp] = tipo
            return tipo, temp
        if clase == 'binaria':
            _, op, izquierdo, derecho, linea = nodo
            tipo_izq, lugar_izq = self.__expresion(izquierdo)
            tipo_der, lugar_der = self.__expresion(derecho)
            tipo = None
            if isinstance(tipo_izq, int) and isinstance(tipo_der, int):
                tipo = self.__tabla_operaciones[tipo_izq][tipo_der]
                if tipo == -1:
                    self.__error_semantico(linea, 'tipos incompatibles en operación aritmética')
                    tipo = None
            temp = self.__nuevo_temp()
            self.codigo_intermedio.append(f'{temp} = {lugar_izq} {op} {lugar_der}')
            self.__tipos_temporales[temp] = tipo
            return tipo, temp
        raise ValueError(f'Expresión desconocida: {clase}')

    def __comprobar_asignacion(self, nombre, tipo_origen, linea):
        tipo_destino = self.__tipo_identificador(nombre, linea)
        if tipo_destino is None or tipo_origen is None:
            return
        if not self.__tabla_asignaciones[tipo_destino][tipo_origen]:
            nombres = {0: 'int', 1: 'float', 2: 'char'}
            self.__error_semantico(
                linea, f'no se puede asignar un valor de tipo '
                       f'{nombres[tipo_origen]} a "{nombre}" '
                       f'de tipo {nombres[tipo_destino]}'
            )

    def __comprobar_condicion(self, condicion):
        _, izquierdo, relacional, derecho, linea = condicion
        tipo_a, lugar_a = self.__expresion(izquierdo)
        tipo_b, lugar_b = self.__expresion(derecho)
        if tipo_a == 2 or tipo_b == 2:
            self.__error_semantico(linea, 'la condición relacional requiere operandos numéricos')
        return lugar_a, relacional, lugar_b

    def __sentencias(self, sentencias):
        for sentencia in sentencias:
            clase = sentencia[0]
            if clase == 'asignacion':
                _, nombre, expresion, linea = sentencia
                tipo, lugar = self.__expresion(expresion)
                self.__comprobar_asignacion(nombre, tipo, linea)
                self.codigo_intermedio.append(f'{nombre} = {lugar}')
            elif clase == 'entrada':
                _, nombre, linea = sentencia
                self.__tipo_identificador(nombre, linea)
                self.codigo_intermedio.append(f'read {nombre}')
            elif clase == 'salida':
                _, contenido, _ = sentencia
                _, lugar = self.__expresion(contenido)
                self.codigo_intermedio.append(f'print {lugar}')
            elif clase == 'iteracion':
                _, cuerpo, condicion, _ = sentencia
                inicio = self.__nueva_etiqueta()
                self.codigo_intermedio.append(f'{inicio}:')
                self.__sentencias(cuerpo)
                a, rel, b = self.__comprobar_condicion(condicion)
                self.codigo_intermedio.append(f'if {a} {rel} {b} goto {inicio}')
            elif clase == 'seleccion':
                _, nombre, casos, por_defecto, linea = sentencia
                tipo = self.__tipo_identificador(nombre, linea)
                if tipo is not None and tipo != 0:
                    self.__error_semantico(linea, f'la expresión de switch "{nombre}" debe ser int')
                final = self.__nueva_etiqueta()
                etiqueta_default = self.__nueva_etiqueta()
                etiquetas_casos = [self.__nueva_etiqueta() for _ in casos]
                vistos = set()
                for caso, etiqueta in zip(casos, etiquetas_casos):
                    _, literal, _, linea_caso = caso
                    if not re.fullmatch(r'\d+', literal):
                        self.__error_semantico(linea_caso, 'el valor de case debe ser un entero')
                    else:
                        valor = int(literal)
                        if valor in vistos:
                            self.__error_semantico(linea_caso, f'valor de case repetido: {literal}')
                        vistos.add(valor)
                    self.codigo_intermedio.append(f'if {nombre} == {literal} goto {etiqueta}')
                self.codigo_intermedio.append(f'goto {etiqueta_default}')
                for caso, etiqueta in zip(casos, etiquetas_casos):
                    self.codigo_intermedio.append(f'{etiqueta}:')
                    self.__sentencias(caso[2])
                    self.codigo_intermedio.append(f'goto {final}')
                self.codigo_intermedio.append(f'{etiqueta_default}:')
                self.__sentencias(por_defecto)
                self.codigo_intermedio.append(f'{final}:')
            else:
                raise ValueError(f'Sentencia no implementada: {clase}')

    # ============================================
    # INICIALIZACIÓN DEFINIDA: ANÁLISIS DE FLUJO
    # ============================================

    def __comprobar_inicializacion_expresion(self, expresion, inicializadas):
        """Valida cada lectura de identificadores en una expresión.

        Los números, caracteres y cadenas no dependen de una variable.
        """
        clase = expresion[0]
        if clase == 'identificador':
            nombre, linea = expresion[1], expresion[2]
            if nombre in self.__tabla_simbolos and nombre not in inicializadas:
                self.__error_semantico(
                    linea, f'variable "{nombre}" utilizada sin inicializar'
                )
        elif clase == 'unaria':
            self.__comprobar_inicializacion_expresion(expresion[2], inicializadas)
        elif clase == 'binaria':
            self.__comprobar_inicializacion_expresion(expresion[2], inicializadas)
            self.__comprobar_inicializacion_expresion(expresion[3], inicializadas)

    def __comprobar_inicializacion_bloque(self, sentencias, inicializadas):
        """Devuelve variables DEFINITIVAMENTE inicializadas al salir del bloque.

        switch: intersección de todos los casos y default (solo las que
        reciben un valor en cualquier camino pueden considerarse inicializadas).
        do-while: el cuerpo se ejecuta al menos una vez, salvo error de ejecución.
        """
        estado = set(inicializadas)
        for sentencia in sentencias:
            clase = sentencia[0]
            if clase == 'asignacion':
                _, nombre, expresion, _linea = sentencia
                self.__comprobar_inicializacion_expresion(expresion, estado)
                if nombre in self.__tabla_simbolos:
                    estado.add(nombre)
            elif clase == 'entrada':
                nombre = sentencia[1]
                if nombre in self.__tabla_simbolos:
                    estado.add(nombre)  # read solo se completa al recibir un dato
            elif clase == 'salida':
                self.__comprobar_inicializacion_expresion(sentencia[1], estado)
            elif clase == 'iteracion':
                _, cuerpo, condicion, _linea = sentencia
                estado = self.__comprobar_inicializacion_bloque(cuerpo, estado)
                # La condición de do-while se evalúa DESPUÉS del cuerpo.
                self.__comprobar_inicializacion_expresion(condicion[1], estado)
                self.__comprobar_inicializacion_expresion(condicion[3], estado)
            elif clase == 'seleccion':
                _, nombre, casos, por_defecto, linea = sentencia
                if nombre in self.__tabla_simbolos and nombre not in estado:
                    self.__error_semantico(
                        linea, f'variable "{nombre}" utilizada sin inicializar'
                    )
                salidas = [
                    self.__comprobar_inicializacion_bloque(caso[2], estado.copy())
                    for caso in casos
                ]
                salidas.append(
                    self.__comprobar_inicializacion_bloque(por_defecto, estado.copy())
                )
                # No se conoce qué case se ejecutará.
                estado = set.intersection(*salidas)
            else:
                raise ValueError(f'Sentencia no implementada: {clase}')
        return estado

    def __generar_error(self, estado, actual, linea):
        esperados = []
        for terminal in self.__terminales:
            if terminal not in self.__tabla.columns:
                continue
            accion = self.__tabla.loc[estado, terminal]
            if pd.notna(accion):
                texto = str(accion).strip()
                if texto and not texto.startswith('ERROR'):
                    esperados.append(terminal)
        if not esperados:
            descripcion = f'símbolo inesperado "{actual}"'
        elif len(esperados) == 1:
            descripcion = f'se esperaba "{esperados[0]}" y se encontró "{actual}"'
        else:
            opciones = ', '.join(f'"{x}"' for x in esperados[:-1])
            descripcion = f'se esperaba {opciones} o "{esperados[-1]}" y se encontró "{actual}"'
        return f'ERROR Sintáctico en línea {linea}: {descripcion}'

    def analisis(self, lexer):
        self.__reiniciar()
        actual = lexer.siguienteToken()
        while True:
            estado = self.__pila[-1]
            terminal, linea, valor = actual
            if estado not in self.__tabla.index:
                self.errores.append(f'ERROR: estado {estado} inexistente en tabla LR')
                break
            if terminal not in self.__terminales or terminal not in self.__tabla.columns:
                self.errores.append(self.__generar_error(estado, terminal, linea))
                break
            celda = self.__tabla.loc[estado, terminal]
            if pd.isna(celda) or str(celda).strip() == '':
                self.errores.append(self.__generar_error(estado, terminal, linea))
                break
            accion = str(celda).strip()
            if accion.startswith('ERROR'):
                partes = accion.split(':', 1)
                descripcion = partes[1].strip() if len(partes) > 1 else f'símbolo inesperado "{terminal}"'
                self.errores.append(f'ERROR Sintáctico en línea {linea}: {descripcion}')
                break
            if re.fullmatch(r'I\d+', accion):
                self.__pila.extend([terminal, accion])
                self.__valores.append(('tok', terminal, valor, linea))
                actual = lexer.siguienteToken()
            elif re.fullmatch(r'P\d+', accion):
                if accion == 'P0':
                    if terminal != '$':
                        self.errores.append(f'ERROR Sintáctico en línea {linea}: aceptación inesperada')
                    else:
                        self.__aceptado = True
                        if not lexer.errores and not self.errores:
                            if len(self.__valores) != 1 or self.__valores[0][0] != 'programa':
                                self.errores.append('ERROR: el programa no generó el árbol sintáctico esperado')
                            else:
                                programa = self.__valores[0]
                                self.__registrar_declaraciones(programa[1])
                                # Validar antes de generar TAC o ejecutar.
                                if not self.errores:
                                    self.__comprobar_inicializacion_bloque(programa[2], set())
                                if not self.errores:
                                    self.__sentencias(programa[2])
                                if not self.errores:
                                    self.programa_validado = programa
                                    self.codigo_intermedio = self.__construir_intermedio_c()
                                    self.codigo_c = self.__construir_codigo_c(programa)
                                    # El main.py sigue guardando codigo_intermedio en .txt.
                                    # Si se desea, guardarCodigoC() genera C de alto nivel por separado.
                                    print('Cadena aceptada')
                    break
                if accion not in self.__producciones:
                    self.errores.append(f'ERROR: producción {accion} no definida')
                    break
                no_terminal, rhs = self.__producciones[accion]
                cantidad = len(rhs)
                if cantidad > len(self.__valores):
                    self.errores.append(f'ERROR: pila semántica insuficiente para {accion}')
                    break
                valores = self.__valores[-cantidad:] if cantidad else []
                if cantidad:
                    del self.__valores[-cantidad:]
                for _ in range(2 * cantidad):
                    self.__pila.pop()
                atributo = self.__atributo(accion, valores)
                estado_origen = self.__pila[-1]
                if no_terminal not in self.__tabla.columns:
                    self.errores.append(f'ERROR: falta columna GOTO {no_terminal}')
                    break
                goto = self.__tabla.loc[estado_origen, no_terminal]
                if pd.isna(goto) or not re.fullmatch(r'I\d+', str(goto).strip()):
                    self.errores.append(f'ERROR: no existe GOTO desde {estado_origen} con {no_terminal}')
                    break
                self.__pila.extend([no_terminal, str(goto).strip()])
                self.__valores.append(atributo)
            else:
                self.errores.append(f'ERROR Sintáctico en línea {linea}: acción no válida "{accion}"')
                break

    # ============================================
    # CÓDIGO INTERMEDIO EN C (TRES DIRECCIONES)
    # ============================================

    def __tipo_lugar(self, lugar):
        """Obtiene el tipo de una variable, temporal o constante del TAC."""
        if lugar in self.__tabla_simbolos:
            return self.__tabla_simbolos[lugar]
        if lugar in self.__tipos_temporales:
            return self.__tipos_temporales[lugar]
        if lugar.startswith('"'):
            return 'string'
        if lugar.startswith("'"):
            return 2
        if re.fullmatch(r'(?:\d+\.\d*|\.\d+|\d+)(?:[eE][+-]?\d+)?', lugar):
            return 1 if '.' in lugar or 'e' in lugar.lower() else 0
        raise ValueError(f'No se pudo determinar el tipo de {lugar!r}')

    def __construir_intermedio_c(self):
        """Convierte TAC interno a C válido, manteniendo saltos goto y temporales."""
        instrucciones = []
        for linea in self.codigo_intermedio:
            if re.fullmatch(r'(?:int|float|char) [A-Za-z_]\w*;', linea):
                continue  # Todas las declaraciones se colocan al principio.
            if re.fullmatch(r'L\d+:', linea):
                instrucciones.append('    ' + linea)
            elif linea.startswith('read '):
                nombre = linea[5:]
                formato = {0: '%d', 1: '%f', 2: ' %c'}[self.__tabla_simbolos[nombre]]
                instrucciones.append(f'    scanf("{formato}", &{nombre});')
            elif linea.startswith('print '):
                lugar = linea[6:]
                tipo = self.__tipo_lugar(lugar)
                formato = {0: '%d', 1: '%g', 2: '%c', 'string': '%s'}[tipo]
                instrucciones.append(f'    printf("{formato}\\n", {lugar});')
            elif linea.startswith('goto '):
                instrucciones.append('    ' + linea + ';')
            elif linea.startswith('if '):
                # Ej.: if opcion == 1 goto L3; o if a <= b goto L5;
                m = re.fullmatch(r'if (.+?) (<=|>=|==|!=|<|>) (.+?) goto (L\d+)', linea)
                if not m:
                    raise ValueError(f'Condición TAC desconocida: {linea}')
                izq, op, der, etiqueta = m.groups()
                instrucciones.append(f'    if ({izq} {op} {der}) goto {etiqueta};')
            elif re.fullmatch(r'[A-Za-z_]\w* = .+', linea):
                instrucciones.append('    ' + linea + ';')
            else:
                raise ValueError(f'Instrucción TAC desconocida: {linea}')

        nombres_tipo = {0: 'int', 1: 'float', 2: 'char'}
        resultado = [
            '/* Codigo intermedio de MiniLang expresado en C (tres direcciones). */',
            '#include <stdio.h>',
            '',
            'int main(void) {',
        ]
        for nombre, tipo in self.__tabla_simbolos.items():
            resultado.append(f'    {nombres_tipo[tipo]} {nombre};')
        for nombre, tipo in self.__tipos_temporales.items():
            resultado.append(f'    {nombres_tipo[tipo]} {nombre};')
        resultado.append('')
        resultado.extend(instrucciones)
        resultado.extend(['', '    return 0;', '}', ''])
        return resultado

    # ============================================
    # CÓDIGO OBJETO: PROGRAMA C EJECUTABLE
    # ============================================

    @staticmethod
    def __nombre_c(nombre):
        """Prefijo para no chocar con palabras reservadas o funciones de C."""
        return 'ml_' + nombre

    def __expresion_c(self, nodo):
        """Convierte el AST de la expresión a C sin alterar el TAC."""
        clase = nodo[0]
        if clase == 'identificador':
            return self.__nombre_c(nodo[1])
        if clase in ('numero', 'caracter', 'string'):
            return nodo[1]
        if clase == 'unaria':
            return '(' + nodo[1] + self.__expresion_c(nodo[2]) + ')'
        if clase == 'binaria':
            return '(' + self.__expresion_c(nodo[2]) + ' ' + nodo[1] + ' ' + self.__expresion_c(nodo[3]) + ')'
        raise ValueError(f'Expresión no soportada al generar C: {clase}')

    def __tipo_expresion_c(self, nodo):
        """Tipo ya validado durante la fase semántica; sin emitir temporales."""
        clase = nodo[0]
        if clase == 'identificador':
            return self.__tabla_simbolos[nodo[1]]
        if clase == 'numero':
            return 1 if '.' in nodo[1] or 'e' in nodo[1].lower() else 0
        if clase == 'caracter':
            return 2
        if clase == 'string':
            return 'string'
        if clase == 'unaria':
            return self.__tipo_expresion_c(nodo[2])
        if clase == 'binaria':
            tipo_a = self.__tipo_expresion_c(nodo[2])
            tipo_b = self.__tipo_expresion_c(nodo[3])
            return self.__tabla_operaciones[tipo_a][tipo_b]
        raise ValueError(f'Tipo de expresión desconocido: {clase}')

    def __sentencias_c(self, sentencias, nivel=1):
        salida = []
        sangria = '    ' * nivel
        for sentencia in sentencias:
            clase = sentencia[0]
            if clase == 'asignacion':
                _, nombre, expresion, _ = sentencia
                salida.append(f'{sangria}{self.__nombre_c(nombre)} = {self.__expresion_c(expresion)};')
            elif clase == 'entrada':
                _, nombre, _ = sentencia
                tipo = self.__tabla_simbolos[nombre]
                formato = {0: '%d', 1: '%f', 2: ' %c'}[tipo]
                salida.append(f'{sangria}scanf("{formato}", &{self.__nombre_c(nombre)});')
            elif clase == 'salida':
                _, contenido, _ = sentencia
                tipo = self.__tipo_expresion_c(contenido)
                formato = {0: '%d', 1: '%g', 2: '%c', 'string': '%s'}[tipo]
                salida.append(f'{sangria}printf("{formato}\\n", {self.__expresion_c(contenido)});')
            elif clase == 'iteracion':
                _, cuerpo, condicion, _ = sentencia
                _, izquierda, relacion, derecha, _ = condicion
                salida.append(f'{sangria}do {{')
                salida.extend(self.__sentencias_c(cuerpo, nivel + 1))
                condicion_c = f'{self.__expresion_c(izquierda)} {relacion} {self.__expresion_c(derecha)}'
                salida.append(f'{sangria}}} while ({condicion_c});')
            elif clase == 'seleccion':
                _, nombre, casos, defecto, _ = sentencia
                salida.append(f'{sangria}switch ({self.__nombre_c(nombre)}) {{')
                for caso in casos:
                    _, numero, cuerpo, _ = caso
                    salida.append(f'{sangria}    case {numero}:')
                    salida.extend(self.__sentencias_c(cuerpo, nivel + 2))
                    salida.append(f'{sangria}        break;')
                salida.append(f'{sangria}    default:')
                salida.extend(self.__sentencias_c(defecto, nivel + 2))
                salida.append(f'{sangria}}}')
            else:
                raise ValueError(f'Sentencia no implementada en C: {clase}')
        return salida

    def __construir_codigo_c(self, programa):
        """Produce código C completo a partir de un programa MiniLang válido."""
        _, declaraciones, sentencias = programa
        lineas = [
            '/* Generado automáticamente por el compilador MiniLang. */',
            '#include <stdio.h>',
            '',
            'int main(void) {',
        ]
        for declaracion in declaraciones:
            _, tipo_nodo, variables, _ = declaracion
            tipo = tipo_nodo[1]
            for nombre, _ in variables:
                lineas.append(f'    {tipo} {self.__nombre_c(nombre)};')
        lineas.append('')
        lineas.extend(self.__sentencias_c(sentencias))
        lineas.extend(['', '    return 0;', '}', ''])
        return '\n'.join(lineas)

    def guardarCodigoC(self, ruta=None):
        """Guarda el C validado en un archivo; devuelve su ruta absoluta."""
        if not self.codigo_c or self.errores:
            return None
        if ruta is None:
            base = os.path.dirname(os.path.abspath(__file__))
            ruta = os.path.join(base, 'codigo_generado.c')
        with open(ruta, 'w', encoding='utf-8') as archivo:
            archivo.write(self.codigo_c)
        self.archivo_codigo_c = os.path.abspath(ruta)
        return self.archivo_codigo_c

    def imprimirTablaSimbolos(self):
        print('\nIdentificador        Tipo')
        print('-------------------------')
        if not self.__tabla_simbolos:
            print('No hay variables registradas')
        nombres = {0: 'int', 1: 'float', 2: 'char'}
        for nombre, tipo in self.__tabla_simbolos.items():
            print(f'{nombre:<20} {nombres[tipo]}')
