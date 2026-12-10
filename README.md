# MiniLang — Compilador e intérprete

Proyecto académico de **Lenguajes y Autómatas II**. MiniLang permite analizar programas mediante las etapas **léxica, sintáctica (LR) y semántica**, generar código intermedio expresado en C (tres direcciones) y ejecutar programas mediante un intérprete escrito en Python, **sin necesitar GCC**.

## 1. Archivos que se deben utilizar

> **IMPORTANTE:** En el repositorio también hay copias y archivos de prácticas anteriores (por ejemplo, `- LL`, `- LR`, `- copia` o `SemanticoIntermedio`). **No se utilizan para ejecutar la versión actual de MiniLang.**

La estructura principal es:

```text
MiniLang/                       ← raíz del repositorio Git
├── XaviProject.slnx            ← solución de Visual Studio
└── XaviProject/
    ├── XaviProject.vbproj
    ├── Form1.vb                ← interfaz del IDE
    ├── Form1.Designer.vb
    └── Python/
        ├── main.py                  ← compilación y validación
        ├── analizadorLexico.py      ← análisis léxico
        ├── analizadorSintactico.py  ← análisis sintáctico LR, semántico y código intermedio
        ├── interprete.py           ← ejecución del programa validado
        ├── requirements.txt        ← bibliotecas de Python
        └── data/
            └── tablaSintactica.xlsx ← tabla LR vigente
```

**Nombres exactos que importan:**

| Función | Archivo correcto |
| --- | --- |
| Análisis léxico | `analizadorLexico.py` |
| Análisis sintáctico, semántico y generación intermedia | `analizadorSintactico.py` |
| Punto de entrada del compilador | `main.py` |
| Ejecución del programa | `interprete.py` |
| Tabla de análisis LR | `data/tablaSintactica.xlsx` |

**No renombrar** estos archivos. En particular, la tabla que se utiliza es **`tablaSintactica.xlsx`**, sin sufijos como `- LL`, `- Odiseo`, `2` o `- semantico intermedio`.

## 2. Requisitos

- **Python 3** instalado y accesible desde la terminal.
- Dependencias indicadas en `requirements.txt` (`pandas` y `openpyxl`).
- Para utilizar la interfaz de escritorio: **Visual Studio** con las herramientas necesarias para abrir el proyecto de Visual Basic/.NET. **VS Code no es lo mismo que Visual Studio**; quienes solo tengan VS Code pueden utilizar la ejecución por terminal del apartado 4.
- **No se necesita GCC** para ejecutar programas desde el intérprete Python. El C generado se muestra como código intermedio, pero no es lo que ejecuta Python.

Para instalar las dependencias, abre PowerShell en la raíz del repositorio y ejecuta:

```powershell
python -m pip install -r .\XaviProject\Python\requirements.txt
```

Si `python` no funciona, verifica que Python esté instalado y agregado al `PATH`. Si utilizas un entorno virtual (`.venv`), instala las dependencias dentro de ese entorno; **no subas `.venv` a GitHub**.

## 3. Uso con la interfaz de Visual Studio

1. Abre `XaviProject.slnx` en Visual Studio.
2. Ejecuta el proyecto de Visual Basic.
3. Abre o crea un archivo fuente MiniLang con extensión **`.jin`**.
4. Escribe el programa y **guarda el archivo**.
5. Pulsa **Ejecutar**.
6. Consulta las dos áreas del IDE:
   - **Salida:** errores léxicos, sintácticos, semánticos o de ejecución; si todo funciona, también muestra la **salida real del programa**.
   - **Código intermedio:** instrucciones generadas con sintaxis C y temporales.
7. Si el programa contiene `read`, escribe el dato solicitado en el campo **Entrada** y pulsa **Enviar**.

> El análisis automático al editar comprueba el código, pero la **ejecución** del programa se realiza al pulsar **Ejecutar**.

## 4. Uso sin Visual Studio (terminal Python)

Puedes compilar y ejecutar programas MiniLang directamente desde PowerShell o la terminal integrada de VS Code, sin abrir la interfaz gráfica.

Desde la **raíz del repositorio**, crea un archivo `prueba.jin` (por ejemplo en una carpeta `pruebas`) con este contenido:

```c
int a;
a = 2 + 2;
print(a);
```

Si lo guardaste como `pruebas\prueba.jin`, compílalo con:

```powershell
python .\XaviProject\Python\main.py .\pruebas\prueba.jin
```

Si no hay errores, `main.py` genera **en la misma carpeta del `.jin`**:

- `codigo_intermedio.txt`: código intermedio con sintaxis de C.
- `programa_minilang_ast.json`: representación temporal del programa validado, utilizada por el intérprete.

Para ejecutar el programa, usa:

```powershell
python -u .\XaviProject\Python\interprete.py .\pruebas\programa_minilang_ast.json
```

**Salida esperada:**

```text
4
```

Si tu archivo `.jin` está en otra carpeta, ajusta ambas rutas. Si la compilación informa un error, corrígelo primero: **no ejecutes un JSON anterior**. Los comandos anteriores son dos etapas independientes: **compilar** y **ejecutar**.

Para programas que usan `read`, el intérprete solicitará entrada por la terminal. Escribe el valor y pulsa **Enter**.

## 5. Ejemplo de MiniLang

```c
int numero, doble;
print("Ingresa un numero:");
read(numero);
doble = numero * 2;
print(doble);
```

Si introduces `7`, el resultado es `14`.

El lenguaje también admite declaraciones `int`, `float`, `char`, asignaciones, expresiones aritméticas, `switch-case` con `default` y `do-while`.

## 6. Errores y archivos generados

- Si hay un **error léxico, sintáctico o semántico**, se informa el diagnóstico y **no debe ejecutarse** el programa.
- Si ocurre un problema durante la ejecución (por ejemplo, división entre cero), el intérprete muestra un **error de ejecución**.
- `codigo_intermedio.txt` y `programa_minilang_ast.json` son **archivos generados**, no archivos fuente oficiales; conviene excluirlos de Git con `.gitignore`.
- No modifiques las copias antiguas de analizadores o de la tabla pensando que son las utilizadas por MiniLang.

## 7. Trabajo colaborativo con Git

Para descargar el repositorio:

```powershell
git clone https://github.com/nahomi8av-cmyk/MiniLang.git
```

Si el repositorio es privado, debes tener acceso concedido. Antes de trabajar, asegúrate de estar en la rama acordada por el equipo y actualízala con `git pull`. Para cambios grandes, utiliza una rama propia y un Pull Request; evita reemplazar directamente la versión estable.

**Repositorio:** https://github.com/nahomi8av-cmyk/MiniLang
