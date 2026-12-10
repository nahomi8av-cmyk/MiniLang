import re

class AnalizadorLexico:
    def __init__(self):
        self.tokens = [
            ('esp', r'[ \t\r]+'),
            ('lit_string', r'"(?:[^"\\\n]|\\[nrt"\\])*"'),
            ('lit_char', r"'(?:[^'\\\n]|\\[nrt'\\])'"),
            ('num', r'(?:\d+\.\d*|\.\d+|\d+)(?:[eE][+-]?\d+)?'),
            ('id', r'[A-Za-z_][A-Za-z0-9_]*'),
            ('relacional', r'<=|>=|==|!=|<|>'),
            ('asignacion', r'='),
            ('aritmetico', r'[+\-*/]'),
            ('pizq', r'\('), ('pder', r'\)'),
            ('llaveizq', r'\{'), ('llaveder', r'\}'),
            ('coma', r','), ('fins', r';'), ('dos_puntos', r':')
        ]
        self.palabras_reservadas = {
            'int', 'float', 'char', 'read', 'print', 'switch', 'case',
            'default', 'break', 'do', 'while'
        }
        self.errores = []
        self.__codigo = ''
        self.__pos = 0
        self.__linea_actual = 1
        self.__patron_compilado = None

    def cargarCodigo(self, codigo):
        self.__codigo = codigo
        self.__pos = 0
        self.__linea_actual = 1
        self.errores = []
        self.__patron_compilado = re.compile(r'(?P<nueva_linea>\n)|' + '|'.join(
            f'(?P<{nombre}>{patron})' for nombre, patron in self.tokens
        ))

    def siguienteToken(self):
        while self.__pos < len(self.__codigo):
            match = self.__patron_compilado.match(self.__codigo, self.__pos)
            if match:
                tipo, valor = match.lastgroup, match.group()
                self.__pos = match.end()
                if tipo == 'nueva_linea':
                    self.__linea_actual += 1
                    continue
                if tipo == 'esp':
                    continue
                if tipo == 'id':
                    componente = valor if valor in self.palabras_reservadas else 'id'
                elif tipo in ('lit_string', 'lit_char', 'num'):
                    componente = tipo
                else:
                    componente = valor
                return componente, self.__linea_actual, valor
            caracter = self.__codigo[self.__pos]
            if caracter in ('"', "'"):
                inicio = self.__pos
                self.__pos += 1
                while self.__pos < len(self.__codigo) and self.__codigo[self.__pos] not in ('\n', caracter):
                    self.__pos += 1
                if self.__pos < len(self.__codigo) and self.__codigo[self.__pos] == caracter:
                    self.__pos += 1
                fragmento = self.__codigo[inicio:self.__pos]
                self.errores.append(
                    f'ERROR Léxico en línea {self.__linea_actual}: literal inválido o sin cerrar {fragmento!r}'
                )
            else:
                self.errores.append(
                    f'ERROR Léxico en línea {self.__linea_actual}: no reconocido "{caracter}"'
                )
                self.__pos += 1
        return '$', self.__linea_actual, '$'

    def imprimirTokens(self):
        while True:
            token = self.siguienteToken()
            if token[0] == '$': break
            print(f'#{token[1]}\t --> \t{token[0]}')
