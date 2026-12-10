import pandas as pd
import os

class AnalizadorSintactico:

    def __init__(self):
        ruta_base = os.path.dirname(os.path.abspath(__file__))
        ruta_excel = os.path.join(
            ruta_base,
            "data",
            "tablaSintactica.xlsx"
        )

        self.__actual = None
        self.__tabla = pd.read_excel(ruta_excel, index_col=0)
        self.errores = []

    def __esTerminal(self, simbolo):
        return simbolo not in self.__tabla.index


    def analisis(self, lexer):
        self.__pila = ["$", "Programa"]
        self.__actual = lexer.siguienteToken()
        self.errores = []

        while self.__pila:
            top = self.__pila[-1]
            actual = self.__actual[0]
            linea = self.__actual[1]

            #print("Pila:", self.__pila)
            #print("Entrada:", actual)
            #print()

            if top == "$" and actual == "$":
                self.__pila.pop()
                break

            if self.__esTerminal(top):
                if top == actual:
                    self.__pila.pop()
                    if top != "$":
                        self.__actual = lexer.siguienteToken()
                else:
                    descripcion = (f'se esperaba "{top}" y se encontró "{actual}"')
                    self.errores.append(f"ERROR Sintáctico en línea {linea}: {descripcion}")
                    break

            else:
                produccion = self.__tabla.loc[top, actual]
                produccion = str(produccion).strip()
              
                if produccion.startswith("ERROR"):
                    partes = produccion.split(":", 1)
                    descripcion = (
                        partes[1]
                        if len(partes) > 1
                        else "error sintáctico"
                    )

                    self.errores.append(f"ERROR Sintáctico en línea {linea}: {descripcion}")
                    break

                if produccion != "€":
                    self.__pila.pop()
                    simbolos = produccion.split()
                    while simbolos:
                        self.__pila.append(simbolos.pop())
                else:
                    self.__pila.pop()