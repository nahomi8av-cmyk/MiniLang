
import re


class AnalizadorLexico:

    def __init__(self):

        self.tokens = [
            # Espacios
            ("esp", r"[ \t\r]+"),

            # Cadenas de texto
            ("lit_string", r'"(?:[^"\\\n]|\\[nrt"\\])*"'),

            # Literales de carácter
            ("lit_char", r"'(?:[^'\\\n]|\\[nrt'\\])'"),

            # Números enteros, decimales y notación científica
            ("num", r"(?:\d+\.\d*|\.\d+|\d+)(?:[eE][+-]?\d+)?"),

            # Identificadores
            ("id", r"[A-Za-z_][A-Za-z0-9_]*"),

            # Operadores relacionales
            ("relacional", r"<=|>=|==|!=|<|>"),

            # Operador de asignación
            ("opas", r"="),

            # Operadores aritméticos
            ("opar", r"[+\-*/]"),

            # Paréntesis
            ("pizq", r"\("),
            ("pder", r"\)"),

            # Llaves
            ("llave_izq", r"\{"),
            ("llave_der", r"\}"),

            # Otros delimitadores
            ("coma", r","),
            ("fins", r";"),
            ("dos_puntos", r":")
        ]

        # Palabras reservadas de MiniLang
        self.palabras_reservadas = {
            "int",
            "float",
            "char",
            "read",
            "print",
            "switch",
            "case",
            "default",
            "break",
            "do",
            "while"
        }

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

                self.__pos = match.end()

                # Saltar líneas
                if tipo == "nueva_linea":
                    self.__linea_actual += 1
                    continue

                # Ignorar espacios
                if tipo == "esp":
                    continue

                # Operadores y delimitadores
                if tipo in (
                    "relacional",
                    "opas",
                    "opar",
                    "pizq",
                    "pder",
                    "llave_izq",
                    "llave_der",
                    "coma",
                    "fins",
                    "dos_puntos"
                ):
                    componente = valor

                # Identificadores y palabras reservadas
                elif tipo == "id":

                    if valor in self.palabras_reservadas:
                        componente = valor
                    else:
                        componente = "id"

                # Números, caracteres y cadenas
                else:
                    componente = tipo

                return (
                    componente,
                    self.__linea_actual,
                    valor
                )

            else:

                caracter = self.__codigo[self.__pos]

                # Detectar literales inválidos
                if caracter in ('"', "'"):

                    inicio = self.__pos
                    self.__pos += 1

                    while (
                        self.__pos < len(self.__codigo)
                        and self.__codigo[self.__pos]
                        not in ("\n", caracter)
                    ):
                        self.__pos += 1

                    if (
                        self.__pos < len(self.__codigo)
                        and self.__codigo[self.__pos] == caracter
                    ):
                        self.__pos += 1

                    fragmento = self.__codigo[
                        inicio:self.__pos
                    ]

                    self.errores.append(
                        f"ERROR Léxico en línea "
                        f"{self.__linea_actual}: "
                        f"literal inválido o sin cerrar "
                        f"{fragmento!r}"
                    )

                else:

                    self.errores.append(
                        f"ERROR Léxico en línea "
                        f"{self.__linea_actual}: "
                        f'no reconocido "{caracter}"'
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
