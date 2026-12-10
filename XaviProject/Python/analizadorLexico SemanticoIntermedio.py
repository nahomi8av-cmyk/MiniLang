
import re


class AnalizadorLexico:

    def __init__(self):

        self.tokens = [
            # Espacios
            ("esp", r"[ \t\r]+"),

            # Números enteros, decimales y notación científica
            ("num", r"(?:\d+\.\d*|\.\d+|\d+)(?:[eE][+-]?\d+)?"),

            # Identificadores
            ("id", r"[A-Za-z_][A-Za-z0-9_]*"),

            # Operadores
            ("opas", r"="),
            ("opar", r"[+\-*/]"),

            # Delimitadores
            ("pizq", r"\("),
            ("pder", r"\)"),
            ("coma", r","),
            ("fins", r";")
        ]

        # Palabras reservadas de la nueva gramática
        self.palabras_reservadas = (
            "int",
            "float",
            "char"
        )

        self.__codigo = ""
        self.__pos = 0
        self.__linea_actual = 1
        self.__patron_compilado = None

        self.errores = []


    # ==========================================
    # CARGAR CÓDIGO
    # ==========================================

    def cargarCodigo(self, codigo):

        self.__codigo = codigo
        self.__pos = 0
        self.__linea_actual = 1
        self.errores = []

        regex_general = (
            r"(?P<nueva_linea>\n)|"
            + "|".join(
                f"(?P<{nombre}>{patron})"
                for nombre, patron in self.tokens
            )
        )

        self.__patron_compilado = re.compile(regex_general)


    # ==========================================
    # SIGUIENTE TOKEN
    # ==========================================

    def siguienteToken(self):

        while self.__pos < len(self.__codigo):

            match = self.__patron_compilado.match(
                self.__codigo,
                self.__pos
            )

            if match:

                tipo = match.lastgroup
                valor = match.group()

                # Saltar líneas
                if tipo == "nueva_linea":
                    self.__linea_actual += 1
                    self.__pos = match.end()
                    continue

                # Ignorar espacios
                if tipo == "esp":
                    self.__pos = match.end()
                    continue

                # Números
                if tipo == "num":
                    componente = "num"

                # Identificadores y palabras reservadas
                elif tipo == "id":

                    if valor in self.palabras_reservadas:
                        componente = valor
                    else:
                        componente = "id"

                # Operadores y delimitadores
                else:
                    componente = valor

                self.__pos = match.end()

                return (
                    componente,
                    self.__linea_actual,
                    valor
                )

            else:

                self.errores.append(
                    f"ERROR Léxico en línea "
                    f"{self.__linea_actual}: "
                    f'no reconocido "{self.__codigo[self.__pos]}"'
                )

                self.__pos += 1

        # Fin de la entrada
        return ("$", self.__linea_actual, "$")


    # ==========================================
    # IMPRIMIR TOKENS
    # ==========================================

    def imprimirTokens(self):

        while True:

            token = self.siguienteToken()

            if token[0] == "$":
                break

            print(
                f"#{token[1]}\t --> \t{token[0]}"
            )
