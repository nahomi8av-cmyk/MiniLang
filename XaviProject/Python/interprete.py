"""Ejecutor MiniLang: interpreta el AST validado, sin GCC ni eval().
Uso: python -u interprete.py ruta/programa_ast.json
La salida estándar se conecta a la consola del IDE y la entrada a su caja 'Entrada'.
"""
import json
import math
import re
import sys

class ErrorEjecucion(Exception):
    pass

class InterpreteMiniLang:
    def __init__(self, programa, max_pasos=200000):
        self.programa = programa
        self.valores = {}
        self.tipos = {}
        self.pasos = 0
        self.max_pasos = max_pasos

    def paso(self):
        self.pasos += 1
        if self.pasos > self.max_pasos:
            raise ErrorEjecucion('Límite de instrucciones excedido; posible ciclo infinito')

    @staticmethod
    def literal_char(c):
        secuencias = {'\\n': '\n', '\\t': '\t', '\\r': '\r', "\\'": "'", '\\\\': '\\'}
        interior = c[1:-1]
        return secuencias.get(interior, interior)

    @staticmethod
    def literal_string(s):
        # decodificar solo escapes soportados por el lexer
        conversion = {'n': '\n', 't': '\t', 'r': '\r', '"': '"', '\\': '\\'}
        return re.sub(r'\\([nrt"\\])', lambda m: conversion[m.group(1)], s[1:-1])

    def valor(self, expr):
        kind = expr[0]
        if kind == 'identificador':
            nombre = expr[1]
            if nombre not in self.valores:
                raise ErrorEjecucion(f'Variable desconocida: {nombre}')
            valor = self.valores[nombre]
            if valor is None:
                raise ErrorEjecucion(f'Variable "{nombre}" utilizada sin inicializar')
            return valor
        if kind == 'numero':
            texto = expr[1]
            return float(texto) if ('.' in texto or 'e' in texto.lower()) else int(texto)
        if kind == 'caracter':
            return self.literal_char(expr[1])
        if kind == 'string':
            return self.literal_string(expr[1])
        if kind == 'unaria':
            operador, x = expr[1], self.valor(expr[2])
            return +x if operador == '+' else -x
        if kind == 'binaria':
            operador = expr[1]
            a, b = self.valor(expr[2]), self.valor(expr[3])
            if operador == '+': return a + b
            if operador == '-': return a - b
            if operador == '*': return a * b
            if operador == '/':
                if b == 0: raise ErrorEjecucion('División entre cero')
                # En C, división entre enteros trunca hacia cero.
                if isinstance(a, int) and isinstance(b, int):
                    return math.trunc(a / b)
                return a / b
        raise ErrorEjecucion(f'Expresión no soportada: {kind}')

    def condicion(self, nodo):
        a, operador, b = self.valor(nodo[1]), nodo[2], self.valor(nodo[3])
        return {
            '<': lambda: a < b, '>': lambda: a > b,
            '<=': lambda: a <= b, '>=': lambda: a >= b,
            '==': lambda: a == b, '!=': lambda: a != b
        }[operador]()

    def sentencias(self, instrucciones):
        for instr in instrucciones:
            self.paso()
            clase = instr[0]
            if clase == 'asignacion':
                nombre, valor = instr[1], self.valor(instr[2])
                tipo = self.tipos[nombre]
                self.valores[nombre] = float(valor) if tipo == 'float' else int(valor) if tipo == 'int' else valor
            elif clase == 'entrada':
                nombre = instr[1]
                tipo = self.tipos[nombre]
                try:
                    dato = input()
                except EOFError:
                    raise ErrorEjecucion(f'No se recibió entrada para {nombre}')
                try:
                    if tipo == 'int':
                        if not re.fullmatch(r'[+-]?\d+', dato.strip()): raise ValueError()
                        self.valores[nombre] = int(dato)
                    elif tipo == 'float':
                        self.valores[nombre] = float(dato)
                    else:
                        if not dato: raise ValueError()
                        self.valores[nombre] = dato[0]
                except ValueError:
                    raise ErrorEjecucion(f'Entrada inválida para {nombre} ({tipo}): {dato!r}')
            elif clase == 'salida':
                resultado = self.valor(instr[1])
                if isinstance(resultado, float):
                    print(format(resultado, 'g'), flush=True)
                else:
                    print(resultado, flush=True)
            elif clase == 'iteracion':
                while True:
                    self.paso()
                    self.sentencias(instr[1])
                    if not self.condicion(instr[2]): break
            elif clase == 'seleccion':
                nombre_selector = instr[1]
                valor = self.valores[nombre_selector]
                if valor is None:
                    raise ErrorEjecucion(f'Variable "{nombre_selector}" utilizada sin inicializar')
                seleccionado = next((caso[2] for caso in instr[2] if int(caso[1]) == valor), instr[3])
                self.sentencias(seleccionado)
            else:
                raise ErrorEjecucion(f'Instrucción no soportada: {clase}')

    def ejecutar(self):
        if self.programa[0] != 'programa':
            raise ErrorEjecucion('Formato de programa incorrecto')
        for declaracion in self.programa[1]:
            tipo = declaracion[1][1]
            for nombre, _linea in declaracion[2]:
                self.tipos[nombre] = tipo
                self.valores[nombre] = None  # Sin inicializar hasta recibir una asignación o read
        self.sentencias(self.programa[2])

if __name__ == '__main__':
    try:
        if len(sys.argv) != 2: raise ErrorEjecucion('Uso: interprete.py programa_ast.json')
        with open(sys.argv[1], encoding='utf-8') as archivo:
            datos = json.load(archivo)
        InterpreteMiniLang(datos).ejecutar()
    except (ErrorEjecucion, ValueError, ZeroDivisionError, KeyError, TypeError) as exc:
        print(f'ERROR de ejecución: {exc}', file=sys.stderr, flush=True)
        sys.exit(1)
