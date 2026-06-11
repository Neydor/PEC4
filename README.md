# PEC4: Proyecto de Análisis Histórico de La Liga (1995-2025)

**Alumno**: Neydor Gildardo Avila Navarrete  

## Estructura y Organización de Carpetas

La estructura del proyecto es la siguiente:

```text

- src/              
  - main.py         # Fichero principal. Ejecuta los diferentes ejercicios de la PEC.
  - __init__.py     # Inicializador del paquete src
  - config.py       # Variables globales del alumno y timestamp para las gráficas
  - exercises/      # contiene las funciones de los diferentes ejercicios.
    - __init__.py
    - ex1.py      # Carga de datos y funcion 
    - ex2.py      # Partidos jugados totales
    - ex3.py      # Distribución de goles
    - ex4.py      # Partidos ganados en casa/fuera 
    - ex5.py      # Clasificacion global 1995-2025
    - ex6.py      # Dataframe summary_1995_2025. Podium.
    - ex7.py      # Grafo
  - data/           # Directorio del dataset
    - LaLiga_Matches.csv
  - img/            # Gráficas generadas por los ejercicios
    - grafica_ex1_Neydor_Gildardo_Avila_Navarrete_yyyymmdd_HHMMSS.png 
    - grafica_ex2_Neydor_Gildardo_Avila_Navarrete_yyyymmdd_HHMMSS.png 
    - grafica_ex3_Neydor_Gildardo_Avila_Navarrete_yyyymmdd_HHMMSS.png 
    - grafica_ex4_Neydor_Gildardo_Avila_Navarrete_yyyymmdd_HHMMSS.png 
    - grafica_ex5_Neydor_Gildardo_Avila_Navarrete_yyyymmdd_HHMMSS.png 
    - grafica_ex6_Neydor_Gildardo_Avila_Navarrete_yyyymmdd_HHMMSS.png 
    - grafica_ex7_Neydor_Gildardo_Avila_Navarrete_yyyymmdd_HHMMSS.png 
    
- tests/              # Pruebas unitarias
  - __init__.py
  - tests_ex6.py    # Test para fun_total_goals (Ejercicio 6)
- doc/                # Documentación en HTML generada por pydoc
- screenshots/        # Capturas de pantalla de la ejecución y linter
- .gitignore          # Ficheros ignorados por Git
- .pylintrc           # Configuración personalizada de Pylint
- LICENSE             # Fichero de licencia
- README.md           # Información sobre el proyecto, cómo ejecutarlo, cómo comprobar el linting,
generar la documentación y ejecutar los tests.
- requirements.txt    # librerías necesarias
```

---

## Instalación del Proyecto

Siguiendo los pasos para instalar el proyecto en un entorno virtual:

1. Abrir un terminal y situarse en la raíz del proyecto.
2. Creación del entorno virtual `.venv`:
   ```powershell
   python -m venv .venv
   ```
3. Activación del entorno virtual:
   - En **Windows (PowerShell)**:
     ```powershell
     .venv\Scripts\Activate.ps1
     ```
   - En **Windows (Command Prompt)**:
     ```cmd
     .venv\Scripts\activate.bat
     ```
   - En **Linux / macOS**:
     ```bash
     source .venv/bin/activate
     ```
4. Se actualiza `pip` y se instalan las dependencias especificadas en `requirements.txt`:
   ```bash
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt
   ```

---

## Ejecución del Proyecto

El archivo principal es `src/main.py`. 
Este script admite los siguientes argumentos:

- `-h` / `--help`: Muestra la ayuda explicativa.
- `-ex <número>`: Ejecuta de forma incremental y ordenada desde el ejercicio 1 hasta el número indicado (rango del 1 al 7).

NOTA: Me baso de esta documentación https://docs.python.org/es/3/howto/argparse.html para la implementación de los argumentos.

### Ejemplos de uso:

- **Ejecutar todos los ejercicios (del 1 al 7)**:
  ```bash
  python src/main.py -ex 7
  ```
- **Ejecutar de forma incremental hasta el Ejercicio 5**:
  ```bash
  python src/main.py -ex 5
  ```

---

## Comprobación del Análisis Estático (Linting)

Para verificar el cumplimiento de las guías de estilo de código (PEP8), ejecute `pylint` sobre todo el código fuente:

```bash
pylint src/main.py src/config.py src/exercises/
```

Este comando utilizará las reglas definidas en el archivo `.pylintrc` para evaluar el código.

---

## Generación de la Documentación

La documentación se puede generar en formato HTML utilizando la herramienta  `pydoc`. Para generar y exportar la documentación a la carpeta `doc/`, desde la carpeta raiz se ejecuta los siguientes comandos:

### En PowerShell (Windows):

```powershell
# Crear la carpeta doc si no existe
mkdir doc

# Generar archivos HTML en la carpeta doc/
cd doc
$env:PYTHONPATH="../src"
python -m pydoc -w "$pwd/../src/main.py" "$pwd/../src/config.py" "$pwd/../src/exercises/ex1.py" "$pwd/../src/exercises/ex2.py" "$pwd/../src/exercises/ex3.py" "$pwd/../src/exercises/ex4.py" "$pwd/../src/exercises/ex5.py" "$pwd/../src/exercises/ex6.py" "$pwd/../src/exercises/ex7.py"
cd ..
```

### En CMD (Windows):

```cmd
# Crear la carpeta doc si no existe
mkdir doc

# Generar archivos HTML en la carpeta doc/
cd doc
set PYTHONPATH=..\src
python -m pydoc -w "%CD%/../src/main.py" "%CD%/../src/config.py" "%CD%/../src/exercises/ex1.py" "%CD%/../src/exercises/ex2.py" "%CD%/../src/exercises/ex3.py" "%CD%/../src/exercises/ex4.py" "%CD%/../src/exercises/ex5.py" "%CD%/../src/exercises/ex6.py" "%CD%/../src/exercises/ex7.py"
cd ..
```

### En Bash / Zsh (Linux y macOS):

```bash
# Crear la carpeta doc si no existe
mkdir -p doc

# Generar archivos HTML en la carpeta doc/
cd doc
PYTHONPATH=../src python3 -m pydoc -w "$(pwd)/../src/main.py" "$(pwd)/../src/config.py" "$(pwd)/../src/exercises/ex1.py" "$(pwd)/../src/exercises/ex2.py" "$(pwd)/../src/exercises/ex3.py" "$(pwd)/../src/exercises/ex4.py" "$(pwd)/../src/exercises/ex5.py" "$(pwd)/../src/exercises/ex6.py" "$(pwd)/../src/exercises/ex7.py"
cd ..
```

### Alternativa: Ejecución directa con Python (Multiplataforma)

Hemos creado el script `generate_docs.py` en la raíz del proyecto para que no dependas de comandos específicos de consola ni de la configuración manual de variables de entorno de cada sistema operativo. Puedes ejecutarlo en cualquier sistema usando:

```bash
python generate_docs.py
```


---

## Comprobación de tests

PAra ejecutar el unit test del ejercicio 6 del metodo `fun_total_goals` se ejecuta el siguiente comando desde la raíz del proyecto:

```bash
python -m unittest discover -s tests -p "tests_*.py"
```

O directamente ejecutando el archivo del test:

```bash
python tests/tests_ex6.py
```

---

## Licencia

Este proyecto tiene licencia **MIT**. Para más detalles, consulte el archivo `LICENSE` de este repositorio.

---

## Comandos para subir el proyecto a GitHub

Para subir el proyecto a GitHub se ejecuta los siguientes comandos:

```bash
# Inicializar repositorio local 
git init

# Añadir los archivos al área de preparación 
git add .

# Realizar el primer commit
git commit -m "Initial commit - Estructura de proyecto modular para la PEC4 completada"

# Vincular con el repositorio remoto
git remote add origin <URL_DE_TU_REPOSITORIO_GITHUB>

# Cambiar a la rama principal e impulsar los cambios
git branch -M main
git push -u origin main
```
