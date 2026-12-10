from analizadorLexico import AnalizadorLexico
from analizadorSintactico import AnalizadorSintactico
import json
import os
import sys


def main():
    if len(sys.argv) < 2:
        print('ERROR: no se recibió archivo')
        return 1
    ruta = os.path.abspath(sys.argv[1])
    carpeta = os.path.dirname(ruta)
    ruta_txt = os.path.join(carpeta, 'codigo_intermedio.txt')
    ruta_ast = os.path.join(carpeta, 'programa_minilang_ast.json')
    # Una compilación fallida no debe dejar resultados de la ejecución anterior.
    for archivo in (ruta_txt, ruta_ast):
        if os.path.isfile(archivo):
            os.remove(archivo)
    try:
        with open(ruta, encoding='utf-8') as fuente:
            codigo = fuente.read()
        lexer = AnalizadorLexico()
        parser = AnalizadorSintactico()
        lexer.cargarCodigo(codigo)
        parser.analisis(lexer)
        errores = lexer.errores + parser.errores
        if errores:
            print(errores[0])
            return 1
        if parser.programa_validado is None:
            print('ERROR: no se obtuvo un programa válido')
            return 1
        with open(ruta_txt, 'w', encoding='utf-8') as archivo:
            archivo.write('\n'.join(parser.codigo_intermedio) + '\n')
        with open(ruta_ast, 'w', encoding='utf-8') as archivo:
            json.dump(parser.programa_validado, archivo, ensure_ascii=False)
        print('Compilación terminada sin errores')
        return 0
    except (OSError, ValueError, KeyError) as exc:
        print(f'ERROR de compilación: {exc}')
        return 1


if __name__ == '__main__':
    sys.exit(main())
