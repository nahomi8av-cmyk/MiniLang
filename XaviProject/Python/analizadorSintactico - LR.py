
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

        # Terminales de la gramática
        self.__terminales = [
            "id", "num", "int", "float", "char",
            "+", "-", "*", "/", "=", ",", ";",
            "(", ")", "$"
        ]

        # Producciones: (No terminal, cantidad de símbolos)
        self.__producciones = {
            "P1": ("P", 3),
            "P2": ("P", 1),
            "P3": ("Tipo", 1),
            "P4": ("Tipo", 1),
            "P5": ("Tipo", 1),
            "P6": ("V", 3),
            "P7": ("V", 2),
            "P8": ("A", 4),
            "P9": ("Exp", 3),
            "P10": ("Exp", 3),
            "P11": ("Exp", 2),
            "P12": ("E", 3),
            "P13": ("E", 3),
            "P14": ("E", 0),
            "P15": ("Term", 2),
            "P16": ("T", 3),
            "P17": ("T", 3),
            "P18": ("T", 0),
            "P19": ("F", 1),
            "P20": ("F", 1),
            "P21": ("F", 3)
        }

        self.errores = []

    # GENERAR ERROR SINTÁCTICO
    def __generarError(self, estado, actual, linea):
        esperados = []
        for terminal in self.__terminales:
            accion = self.__tabla.loc[estado, terminal]

            # Si existe una acción válida en la tabla
            if pd.notna(accion):
                accion = str(accion).strip()
                if (accion != "" and not accion.startswith("ERROR")):
                    esperados.append(terminal)

        # Construir descripción
        if len(esperados) == 0:
            descripcion = (f'símbolo inesperado "{actual}"')

        elif len(esperados) == 1:
            descripcion = (
                f'se esperaba "{esperados[0]}" '
                f'y se encontró "{actual}"'
            )
        else:
            simbolos = ", ".join(
                f'"{simbolo}"'
                for simbolo in esperados[:-1]
            )

            simbolos += f' ó "{esperados[-1]}"'

            descripcion = (
                f'se esperaba {simbolos} '
                f'y se encontró "{actual}"'
            )

        return (
            f"ERROR Sintáctico en línea {linea}: "
            f"{descripcion}"
        )


    def analisis(self, lexer):
        self.__pila = ["$", "I0"]
        self.__actual = lexer.siguienteToken()
        self.errores = []

        while True:
            estado = self.__pila[-1]
            actual = self.__actual[0]
            linea = self.__actual[1]

            # print("Pila:", self.__pila)
            # print("Entrada:", actual)

            # CONSULTAR TABLA

            # Si el token no existe como columna,
            # se trata como símbolo inesperado.
            if actual not in self.__tabla.columns:
                self.errores.append(
                    self.__generarError(estado, actual, linea)
                )
                break
            accion = self.__tabla.loc[estado, actual]
            
            # ERROR
        
            # Las celdas vacías se consideran errores.
            if pd.isna(accion) or str(accion).strip() == "":
                self.errores.append(
                    self.__generarError(estado, actual, linea)
                )
                break
            accion = str(accion).strip()

            # Si una celda contiene un ERROR personalizado
            if accion.startswith("ERROR"):
                partes = accion.split(":", 1)
                descripcion = (
                    partes[1].strip()
                    if len(partes) > 1
                    else f'símbolo inesperado "{actual}"'
                )
                self.errores.append(
                    f"ERROR Sintáctico en línea {linea}: {descripcion}"
                )
                break

            # DESPLAZAMIENTO
    
            elif accion.startswith("I"):
                self.__pila.append(actual)
                self.__pila.append(accion)

                self.__actual = lexer.siguienteToken()

            # REDUCCIÓN

            elif accion.startswith("P"):
                # P0 indica aceptación
                if accion == "P0":
                    if actual == "$":
                        if len(lexer.errores) == 0:
                            print("Cadena aceptada")
                    else:
                        self.errores.append(
                            f"ERROR Sintáctico en línea {linea}: "
                            "aceptación inesperada"
                        )
                    break
                # Consultar producción
                if accion not in self.__producciones:
                    self.errores.append(
                        f"ERROR: producción {accion} no definida"
                    )
                    break
                no_terminal, cantidad = (
                    self.__producciones[accion]
                )
                # Dos pops por cada símbolo
                cantidad_pops = cantidad * 2
                for _ in range(cantidad_pops):
                    self.__pila.pop()

                # Estado que quedó en la cima
                estado = self.__pila[-1]

                # CONSULTAR IR_A
                nuevo_estado = self.__tabla.loc[
                    estado,
                    no_terminal
                ]
                # Validar que exista un IR_A
                if (
                    pd.isna(nuevo_estado)
                    or str(nuevo_estado).strip() == ""
                ):
                    self.errores.append(
                        f"ERROR: no existe transición GOTO "
                        f"desde {estado} con {no_terminal}"
                    )
                    break
                nuevo_estado = str(nuevo_estado).strip()

                # Push del no terminal y nuevo estado
                self.__pila.append(no_terminal)
                self.__pila.append(nuevo_estado)

            # ACCIÓN DESCONOCIDA
            else:
                self.errores.append(f"ERROR Sintáctico en línea {linea}: "f'acción no válida "{accion}"')
                break
