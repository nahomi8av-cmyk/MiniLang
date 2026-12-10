import re


class AnalizadorLexico:

    def __init__(self):

        self.tokens = [
            # Espacios
            ('esp', r'[ \t]+'),

            # Números
            ('num', r'(?:\d+\.\d*|\.\d+|\d+)(?:[eE]-?\d+)?'),

            # Identificadores
            ('id', r'[A-Za-z_][A-Za-z0-9_]*'),

            # Operadores
            ('opas', r'='),
            ('opar', r'[+\-*/]'),

            # Delimitadores y puntuación
            ('pizq', r'\('),
            ('pder', r'\)'),
            ('coma', r','),
            ('fins', r';'),
            ('punto', r'\.'),
        ]

        self.palabras_reservadas = (
            "CONST",
            "VAR",
            "PROCEDURE",
            "BEGIN",
            "END"
        )

        self.__codigo = ""
        self.__pos = 0
        self.__linea_actual = 1
        self.__patron_compilado = None
        self.__ultimo_token = None

        self.errores = []

        self.tabla_global = {
            "nombre": "global",
            "simbolos": [],
            "subtablas": [],
            "padre": None
        }

        self.__scope_actual = self.tabla_global
        self.__pila_scopes = []

        self.__tipo_declaracion = None
        self.__constante_actual = None
        self.__procedimiento_actual = None
        self.__nivel_begin = 0

    def cargarCodigo(self, codigo):

        self.__codigo = codigo
        self.__pos = 0
        self.__linea_actual = 1
        self.__ultimo_token = None

        self.errores = []

        self.tabla_global = {
            "nombre": "global",
            "simbolos": [],
            "subtablas": [],
            "padre": None
        }

        self.__scope_actual = self.tabla_global
        self.__pila_scopes = []

        self.__tipo_declaracion = None
        self.__constante_actual = None
        self.__procedimiento_actual = None
        self.__nivel_begin = 0

        regex_general = (
            r'(?P<nueva_linea>\n)|'
            + '|'.join(
                f'(?P<{nombre}>{patron})'
                for nombre, patron in self.tokens
            )
        )

        self.__patron_compilado = re.compile(regex_general)

    def __agregarSimbolo(
        self,
        componente,
        nombre,
        valor="-",
        tipo="-",
        link="-"
    ):

        simbolo = {
            "componente": componente,
            "nombre": nombre,
            "valor": valor,
            "tipo": tipo,
            "link": link
        }

        self.__scope_actual["simbolos"].append(simbolo)

        return simbolo

    def __crearSubtabla(self, nombre):

        nueva_tabla = {
            "nombre": nombre,
            "simbolos": [],
            "subtablas": [],
            "padre": self.__scope_actual
        }

        self.__scope_actual["subtablas"].append(nueva_tabla)

        return nueva_tabla

    def __existeEnScopeActual(self, nombre):

        for simbolo in self.__scope_actual["simbolos"]:

            if (
                simbolo["nombre"] == nombre
                and simbolo["tipo"] in (
                    "constante",
                    "variable",
                    "procedimiento"
                )
            ):
                return True

        return False

    def buscarSimbolo(self, nombre, tabla=None):

        if tabla is None:
            tabla = self.__scope_actual

        for simbolo in tabla["simbolos"]:

            if (
                simbolo["nombre"] == nombre
                and simbolo["tipo"] in (
                    "constante",
                    "variable",
                    "procedimiento"
                )
            ):
                return simbolo

        if tabla["padre"] is not None:

            return self.buscarSimbolo(
                nombre,
                tabla["padre"]
            )

        return None

    def __declararSimbolo(
        self,
        nombre,
        tipo,
        valor="-",
        link="-"
    ):

        if self.__existeEnScopeActual(nombre):

            self.errores.append(
                f'ERROR Léxico en línea '
                f'{self.__linea_actual}: '
                f'"{nombre}" ya fue declarado '
                f'en este ámbito'
            )
            return None

        return self.__agregarSimbolo(
            componente="id",
            nombre=nombre,
            valor=valor,
            tipo=tipo,
            link=link
        )

    def siguienteToken(self):
        while self.__pos < len(self.__codigo):
            match = self.__patron_compilado.match(
                self.__codigo,
                self.__pos
            )
            if match:
                tipo = match.lastgroup
                valor = match.group()

                if tipo == "nueva_linea":
                    self.__linea_actual += 1
                    self.__pos = match.end()
                    continue

                elif tipo == "esp":
                    self.__pos = match.end()
                    continue

                elif tipo == "num":
                    valor = self.__normalizar_numero(valor)
                    componente = "num"

                    if (self.__tipo_declaracion == "constante" and self.__constante_actual is not None):
                        self.__constante_actual["valor"] = valor
                        self.__constante_actual = None

                elif tipo == "id":
                    if valor in self.palabras_reservadas:
                        componente = valor

                        if valor == "CONST":
                            self.__tipo_declaracion = "constante"

                        elif valor == "VAR":
                            self.__tipo_declaracion = "variable"

                        elif valor == "PROCEDURE":
                            self.__tipo_declaracion = "procedimiento"

                        elif valor == "BEGIN":
                            self.__tipo_declaracion = None
                            if self.__scope_actual != self.tabla_global:
                                self.__nivel_begin += 1

                        elif valor == "END":
                            if self.__scope_actual != self.tabla_global:
                                self.__nivel_begin -= 1

                                if self.__nivel_begin == 0:
                                    if self.__pila_scopes:

                                        self.__scope_actual = (self.__pila_scopes.pop())

                                    else:
                                        self.__scope_actual = (self.tabla_global)

                    else:
                        componente = "id"

                        if self.__tipo_declaracion == "constante":
                            simbolo = self.__declararSimbolo(
                                nombre=valor,
                                tipo="constante"
                            )

                            self.__constante_actual = simbolo

                        elif self.__tipo_declaracion == "variable":

                            self.__declararSimbolo(
                                nombre=valor,
                                tipo="variable"
                            )

                        elif self.__tipo_declaracion == "procedimiento":

                            nombre_tabla = f"TS_{valor}"

                            simbolo = self.__declararSimbolo(
                                nombre=valor,
                                tipo="procedimiento",
                                link=nombre_tabla
                            )

                            if simbolo is not None:
                                nueva_tabla = (self.__crearSubtabla(nombre_tabla))

                                self.__pila_scopes.append(self.__scope_actual)
                                self.__scope_actual = nueva_tabla
                                self.__procedimiento_actual = valor
                                self.__nivel_begin = 0

                            self.__tipo_declaracion = None

                        else:
                            simbolo = self.buscarSimbolo(valor)
                            if simbolo is None:
                                self.errores.append(
                                    f'ERROR Léxico en línea '
                                    f'{self.__linea_actual}: '
                                    f'identificador "{valor}" '
                                    f'no declarado'
                                )

                else:
                    componente = valor

                    if valor == ";":
                        # Termina CONST o VAR.
                        if self.__tipo_declaracion in ("constante","variable"):

                            self.__tipo_declaracion = None
                            self.__constante_actual = None

                self.__pos = match.end()

                self.__ultimo_token = (componente,self.__linea_actual)

                return self.__ultimo_token

            else:
                self.errores.append(
                    f'ERROR Léxico en línea '
                    f'{self.__linea_actual}: '
                    f'no reconocido '
                    f'"{self.__codigo[self.__pos]}"'
                )

                self.__pos += 1


        return ("$", self.__linea_actual)

    def imprimirTokens(self):

        while True:
            token = self.siguienteToken()
            if token[0] == "$":
                break
            print(
                f"#{token[1]}\t --> \t{token[0]}"
            )

    def imprimirTabla(self, tabla=None, nivel=0):

        if tabla is None:
            tabla = self.tabla_global

        tabs = "    " * nivel

        print(f"\n{tabs}TABLA: {tabla['nombre']}")

        print(
            f"{tabs}"
            f"Componente | Nombre | Valor | Tipo | Link"
        )

        for simbolo in tabla["simbolos"]:
            print(
                f"{tabs}"
                f"{simbolo['componente']} | "
                f"{simbolo['nombre']} | "
                f"{simbolo['valor']} | "
                f"{simbolo['tipo']} | "
                f"{simbolo['link']}"
            )

        for subtabla in tabla["subtablas"]:
            self.imprimirTabla(
                subtabla,
                nivel + 1
            )

    def __normalizar_numero(self, bloque):
        es_float = (
            "." in bloque
            or "e" in bloque
            or "E" in bloque
        )
        if bloque.startswith("."):
            bloque = "0" + bloque
        exponente = ""
        match_exp = re.search(
            r'([eE])(-?)([0-9]+)$',
            bloque
        )
        if match_exp:
            letra_e = match_exp.group(1)
            signo_exp = match_exp.group(2)
            numero_exp = match_exp.group(3)
            numero_exp = numero_exp.lstrip("0")
            if numero_exp == "":
                numero_exp = "0"
            exponente = (
                letra_e
                + signo_exp
                + numero_exp
            )
            bloque = bloque[:match_exp.start()]
        if "." in bloque:
            entero, decimal = bloque.split(".", 1)
            entero = entero.lstrip("0")
            if entero == "":
                entero = "0"
            decimal = decimal.rstrip("0")
            if decimal == "":
                if es_float:
                    bloque = entero + ".0"
                else:
                    bloque = entero
            else:
                bloque = entero + "." + decimal
        else:
            bloque = bloque.lstrip("0")
            if bloque == "":
                bloque = "0"

        return bloque + exponente