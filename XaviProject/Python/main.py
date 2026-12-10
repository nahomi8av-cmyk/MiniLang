from analizadorLexico import AnalizadorLexico
from analizadorSintactico import AnalizadorSintactico
import sys
import os

def main():
    lexer = AnalizadorLexico()
    parser = AnalizadorSintactico()
    
    if len(sys.argv) < 2:
        print("Error: no se recibió archivo")
        return

    ruta = sys.argv[1]

    try:
        with open(ruta, "r", encoding="utf-8") as f:
            cod = f.read()
    except Exception as e:
        print(f"Error al abrir archivo: {e}")
        return
    
    lexer.cargarCodigo(cod)
    print("========== ANÁLISIS LÉXICO ==========")
    #while True:
        #token = lexer.siguienteToken()
        #if token[0] == "$":
            #break
    #lexer.imprimirTabla()
    lexer.imprimirTokens()

    lexer.cargarCodigo(cod)
    print("========== ANÁLISIS SINTÁCTICO ==========")
    parser.analisis(lexer)
    
    if lexer.errores:
        print(lexer.errores[0])

    error_sintactico = next(
        (error for error in parser.errores
        if error.startswith("ERROR Sintáctico")),
        None
    )

    if error_sintactico:
        print(error_sintactico)

    # ERRORES SEMÁNTICOS
    error_semantico = next(
        (error for error in parser.errores
        if error.startswith("ERROR Semántico")),
        None
    )

    if error_semantico:
        print(error_semantico)

    
    
    if not lexer.errores and not parser.errores:

        print("\n========== CÓDIGO INTERMEDIO ==========")

        for instruccion in parser.codigo_intermedio:
            print(instruccion)

        carpeta_salida = os.path.dirname(os.path.abspath(ruta))
        ruta_salida = os.path.join(carpeta_salida, "codigo_intermedio.txt")

        try:
            with open(ruta_salida, "w", encoding="utf-8") as archivo:
                for instruccion in parser.codigo_intermedio:
                    archivo.write(instruccion + "\n")

            print(f"\nCódigo intermedio guardado en: {ruta_salida}")

        except OSError as error:
            print(f"\nNo se pudo guardar el código intermedio: {error}")

        print("\nCompilación terminada sin errores")



if __name__ == '__main__':
    main()