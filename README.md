# Sistema Modular de Configuración y Gestión de Usuarios

##  Descripción

Este proyecto consiste en una aplicación modular desarrollada en **Python** que permite gestionar usuarios desde la consola.

El proyecto fue desarrollado aplicando diferentes conceptos de Python y buenas prácticas de organización, entre ellos:

* Entornos virtuales.
* Gestión de dependencias.
* Variables de entorno.
* Módulos y paquetes.
* Validación de datos.
* Manejo de excepciones.
* Organización estructurada del proyecto.
* Documentación mediante `README.md`.

La aplicación permite registrar usuarios, listar los usuarios registrados y realizar búsquedas por nombre.

---

##  Objetivo

Desarrollar una aplicación modular en Python que permita gestionar usuarios desde consola utilizando:

* Un entorno virtual para aislar las dependencias del proyecto.
* `pip` para la instalación y gestión de dependencias.
* `python-dotenv` para trabajar con variables de entorno.
* Módulos y paquetes para organizar el código.
* Excepciones para controlar errores.
* Validaciones para controlar los datos ingresados por el usuario.

---

#  Tecnologías utilizadas

* **Python 3**
* **venv** para crear el entorno virtual.
* **pip** para gestionar las dependencias.
* **python-dotenv** para cargar variables de entorno.
* **Visual Studio Code** como entorno de desarrollo.
* **Git/GitHub** para el control de versiones, si se utiliza.

---

#  Estructura del proyecto

```text
sistema_usuarios/
│
├── app/
│   ├── __init__.py
│   │
│   ├── usuarios/
│   │   ├── __init__.py
│   │   ├── gestor.py
│   │   └── validaciones.py
│   │
│   └── config/
│       ├── __init__.py
│       └── settings.py
│
├── .env
├── .env.example
├── main.py
├── requirements.txt
└── README.md
```

Durante el desarrollo también se crea un entorno virtual llamado `venv`:

```text
sistema_usuarios/
│
├── venv/
│
├── app/
│   ├── __init__.py
│   │
│   ├── usuarios/
│   │   ├── __init__.py
│   │   ├── gestor.py
│   │   └── validaciones.py
│   │
│   └── config/
│       ├── __init__.py
│       └── settings.py
│
├── .env
├── .env.example
├── main.py
├── requirements.txt
└── README.md
```



#  Descripción de los archivos y módulos

## `main.py`

Es el archivo principal de la aplicación y funciona como punto de entrada del sistema.

Sus responsabilidades son:

* Mostrar el menú principal.
* Recibir las opciones del usuario.
* Solicitar los datos para registrar usuarios.
* Mostrar los usuarios registrados.
* Realizar búsquedas.
* Mostrar mensajes al usuario.
* Manejar excepciones mediante `try-except`.

---

## `app/`

Es el paquete principal de la aplicación.

Dentro de esta carpeta se encuentran los diferentes módulos que contienen la lógica del sistema.

El objetivo es evitar colocar todo el código en un único archivo.

---

## `app/usuarios/`

Este paquete contiene los módulos relacionados directamente con la gestión de usuarios.

Dentro se encuentran:

```text
usuarios/
├── __init__.py
├── gestor.py
└── validaciones.py
```

---

## `gestor.py`

Contiene la clase `GestorUsuarios`.

Esta clase se encarga de administrar los usuarios del sistema.

Sus principales funciones son:

* Registrar usuarios.
* Listar usuarios.
* Buscar usuarios.

Los usuarios se almacenan temporalmente en una lista durante la ejecución del programa.

Ejemplo de los datos almacenados:

```python
[
    {
        "nombre": "Sebastian",
        "edad": 25
    },
    {
        "nombre": "Carlos",
        "edad": 30
    }
]
```

---

## `validaciones.py`

Este módulo contiene las funciones encargadas de validar los datos ingresados.

Se realizan validaciones para:

* Evitar nombres vacíos.
* Comprobar que el nombre tenga mínimo 3 caracteres.
* Validar que la edad sea igual o superior a 18 años.
* Validar que la edad no sea superior a 100 años.

Cuando un dato no cumple las condiciones establecidas, se utiliza `ValueError` para generar una excepción.

---

## `app/config/`

Este paquete contiene los módulos relacionados con la configuración de la aplicación.

Su estructura es:

```text
config/
├── __init__.py
└── settings.py
```

---

## `settings.py`

Este módulo se encarga de cargar las variables de entorno almacenadas en el archivo `.env`.

Para realizar esta tarea se utiliza la librería `python-dotenv`.

Las variables utilizadas por el proyecto son:

```text
APP_NAME
APP_VERSION
ADMIN_USER
```

---

## `__init__.py`

Los archivos `__init__.py` permiten organizar las carpetas como paquetes de Python.

En este proyecto se utilizan:

```text
app/__init__.py
app/usuarios/__init__.py
app/config/__init__.py
```

No es necesario colocar código dentro de estos archivos para el funcionamiento básico del proyecto.

---

#  Configuración del entorno virtual

Para evitar instalar las dependencias directamente en el sistema operativo, se utiliza un entorno virtual.

El entorno virtual permite mantener aisladas las dependencias de este proyecto.

## 1. Crear el entorno virtual

Desde la terminal, ubicándose en la carpeta principal del proyecto, se ejecuta:

```bash
python -m venv venv
```

Este comando crea una carpeta llamada:

```text
venv/
```

---

# ▶ Activación del entorno virtual

## Windows PowerShell

Para activar el entorno virtual en PowerShell se utiliza:

```powershell
.\venv\Scripts\Activate.ps1
```

Cuando se activa correctamente, la terminal mostrará algo similar a:

```text
(venv) PS C:\Users\Usuario\sistema_usuarios>
```

La aparición de `(venv)` indica que el entorno virtual está activo.

## Windows CMD

Si se utiliza CMD:

```cmd
venv\Scripts\activate
```

---

#  Instalación de dependencias

Con el entorno virtual activado se instala la dependencia `python-dotenv`.

El comando utilizado es:

```bash
pip install python-dotenv
```

Esta librería permite cargar las variables almacenadas en el archivo `.env`.

---

#  Archivo requirements.txt

Después de instalar las dependencias se genera el archivo `requirements.txt` utilizando:

```bash
pip freeze > requirements.txt
```

El archivo contiene las dependencias necesarias para ejecutar el proyecto.

Por ejemplo:

```text
python-dotenv==1.1.1
```

> La versión puede variar dependiendo de la versión instalada en el entorno.

Para instalar posteriormente todas las dependencias del proyecto se puede utilizar:

```bash
pip install -r requirements.txt
```

---

#  Variables de entorno

El proyecto utiliza variables de entorno para almacenar información de configuración.

Para esto se utiliza un archivo llamado:

```text
.env
```

El archivo contiene:

```env
APP_NAME=Sistema Usuarios
APP_VERSION=1.0
ADMIN_USER=admin
```

Estas variables son cargadas mediante la librería `python-dotenv`.

---



#  Seguridad del archivo `.env`

El archivo `.env` puede contener información de configuración que no debería publicarse en repositorios públicos.

Por esta razón, se recomienda agregar `.env` al archivo `.gitignore`.

Ejemplo:

```gitignore
venv/
.env
__pycache__/
*.pyc
```

De esta forma se evita subir accidentalmente el archivo `.env` y el entorno virtual al repositorio.

---

# ▶ Ejecución del proyecto

Para ejecutar el sistema se debe tener el entorno virtual activo.

Primero se activa:

```powershell
.\venv\Scripts\Activate.ps1
```

Después se ejecuta:

```bash
python main.py
```

---

#  Funcionamiento del sistema

Al iniciar el programa se muestra un menú similar al siguiente:

```text
========================================
     SISTEMA DE GESTIÓN DE USUARIOS
========================================
Aplicación: Sistema Usuarios
Versión: 1.0
Administrador: admin
========================================
1. Registrar usuario
2. Listar usuarios
3. Buscar usuario
4. Salir
Seleccione una opción:
```

La información de la aplicación se obtiene desde las variables de entorno configuradas en `.env`.

---

#  Registrar usuario

Para registrar un usuario se selecciona la opción:

```text
1
```

El sistema solicita:

```text
Ingrese el nombre: Sebastian
Ingrese la edad: 25
```

Si los datos son correctos, se muestra:

```text
Usuario registrado correctamente.
```

---

#  Listar usuarios

Para mostrar los usuarios registrados se selecciona:

```text
2
```

El sistema puede mostrar:

```text
--- LISTA DE USUARIOS ---
Nombre: Sebastian | Edad: 25
Nombre: Carlos | Edad: 30
```

Los usuarios se almacenan en memoria mientras el programa está en ejecución.

---

#  Buscar usuario

Para buscar un usuario se selecciona:

```text
3
```

Después se introduce el nombre:

```text
Ingrese el nombre a buscar: Sebastian
```

Si el usuario existe, se muestra:

```text
Usuario encontrado: Sebastian - 25 años
```

Si no existe:

```text
Usuario no encontrado.
```

---

#  Validación de datos

El sistema implementa diferentes validaciones para evitar el ingreso de información incorrecta.

## Nombre vacío

No se permite registrar un usuario sin nombre.

Ejemplo:

```text
Ingrese el nombre:
```

El sistema muestra:

```text
Error: El nombre no puede estar vacío.
```

---

## Nombre demasiado corto

El nombre debe tener como mínimo 3 caracteres.

Por ejemplo:

```text
Ingrese el nombre: Jo
```

Resultado:

```text
Error: El nombre debe tener al menos 3 caracteres.
```

---

## Edad menor de 18 años

El sistema solamente permite registrar usuarios con edades entre 18 y 100 años.

Ejemplo:

```text
Ingrese el nombre: Carlos
Ingrese la edad: 15
```

Resultado:

```text
Error: La edad debe ser de 18 años o más.
```

---

## Edad mayor de 100 años

Si se introduce:

```text
Ingrese la edad: 120
```

el sistema muestra:

```text
Error: La edad no puede ser mayor de 100 años.
```

---

#  Manejo de excepciones

El sistema utiliza excepciones para controlar errores durante la ejecución.

En `main.py` se utiliza:

```python
try:
    # Código que puede generar un error
except ValueError as error:
    print(f"Error: {error}")
```

Esto permite que el programa controle los errores y muestre mensajes comprensibles al usuario en lugar de finalizar inesperadamente.

Por ejemplo, si el usuario introduce:

```text
Ingrese la edad: abc
```

Python no puede convertir ese valor a entero mediante:

```python
int("abc")
```

Por lo tanto, se genera un `ValueError`.

El programa captura la excepción y muestra el mensaje correspondiente.

---

#  Modularización

Una de las características principales del proyecto es la separación de responsabilidades.

La aplicación está dividida de la siguiente manera:

```text
main.py
   │
   ├── settings.py
   │      │
   │      └── .env
   │
   └── gestor.py
          │
          └── validaciones.py
```

Cada módulo tiene una responsabilidad específica.

Esto permite que el código sea:

* Más organizado.
* Más fácil de comprender.
* Más fácil de mantener.
* Más fácil de modificar.
* Más fácil de reutilizar.

---

#  Flujo de funcionamiento

El funcionamiento general del programa puede representarse de la siguiente manera:

```text
Inicio
  │
  ▼
main.py
  │
  ▼
Carga de configuración
  │
  ▼
settings.py
  │
  ▼
.env
  │
  ▼
Mostrar menú
  │
  ├───────────────┐
  │               │
  ▼               ▼
Registrar       Buscar/Listar
usuario          usuario
  │               │
  ▼               │
Validaciones      │
  │               │
  ▼               │
Guardar usuario   │
  │               │
  └───────┬───────┘
          │
          ▼
       Mostrar
       resultado
          │
          ▼
        Menú
          │
          ▼
         Salir
```

---

#  Evidencias de aprendizaje

A continuación se presentan las evidencias solicitadas para el proyecto.

## Evidencia 1 — Creación del entorno virtual

Se debe incluir una captura de pantalla donde se observe la ejecución del comando:

```bash
python -m venv venv
```

### Captura

![Creacion entorno virtual](/imagenes/creacion_entorno_virtual.png)

---



## Evidencia 2 — Instalación de dependencias

Se debe mostrar la instalación de `python-dotenv`:

```bash
pip install python-dotenv
```

### Captura

![Instalacion de dependencias](/imagenes/instalacion_dependencia.png)
---

## Evidencia 3 — Archivo requirements.txt

Se debe mostrar el archivo:

```text
requirements.txt
```

con la dependencia instalada.

Ejemplo:

```text
python-dotenv==1.1.1
```

### Captura

![Archivo requirement](/imagenes/creacion_archivo_requirements_version.png)

---

## Evidencia 4 — Variables de entorno

Se debe mostrar el archivo `.env` con las variables:

```env
APP_NAME=Sistema Usuarios
APP_VERSION=1.0
ADMIN_USER=admin
```

### Captura

![Configuracion .env](/imagenes/configuracion_de_aplicacion.png)

---

## Evidencia 5 — Ejecución del sistema

Se debe mostrar la ejecución del proyecto mediante:

```bash
python main.py
```

y el menú principal.

### Captura

![Ejecucion del sistema](/imagenes/ejecucion_del_reto.png)

---

## Evidencia 6 — Registro de usuario

Se debe mostrar el proceso de registro de un usuario.

Ejemplo:

```text
Ingrese el nombre: Sebastian
Ingrese la edad: 25

Usuario registrado correctamente.
```

### Captura

![Registro usuario](/imagenes/registro_usuario.png)

---

## Evidencia 7 — Listado de usuarios

Se debe mostrar la lista de usuarios registrados.

Ejemplo:

```text
--- LISTA DE USUARIOS ---
Nombre: Sebastian | Edad: 25
```

### Captura

![Lista de usuarios](/imagenes/lista_usuarios.png)

---

## Evidencia 8 — Búsqueda de usuario

Se debe mostrar la búsqueda de un usuario existente.

Ejemplo:

```text
Ingrese el nombre a buscar: Sebastian

Usuario encontrado: Sebastian - 25 años
```

### Captura

![Busqueda](/imagenes/busqueda_usuario.png)

---

## Evidencia 9 — Validación y manejo de errores

Se debe mostrar una prueba de validación.

Por ejemplo, ingresar una edad menor de 18 años:

```text
Ingrese el nombre: Carlos
Ingrese la edad: 15

Error: La edad debe ser de 18 años o más.
```

### Captura

![Validacion](/imagenes/validacion_menor_edad.png)

---


#  Conceptos aplicados

Durante el desarrollo del proyecto se aplicaron los siguientes conceptos:

| Concepto                | Aplicación en el proyecto                              |
| ----------------------- | ------------------------------------------------------ |
| Entorno virtual         | Se utiliza `venv` para aislar las dependencias         |
| Gestión de dependencias | Se utiliza `pip`                                       |
| `requirements.txt`      | Registra las dependencias del proyecto                 |
| Variables de entorno    | Se utiliza `.env`                                      |
| `python-dotenv`         | Permite cargar las variables de `.env`                 |
| Módulos                 | `gestor.py`, `validaciones.py` y `settings.py`         |
| Paquetes                | `app`, `usuarios` y `config`                           |
| Funciones               | Validaciones y operaciones del sistema                 |
| Clases                  | `GestorUsuarios`                                       |
| Listas                  | Almacenamiento temporal de usuarios                    |
| Diccionarios            | Representación de cada usuario                         |
| Excepciones             | Manejo de errores mediante `try-except` y `ValueError` |
| Validaciones            | Control de nombres y edades                            |
| Documentación           | Archivo `README.md`                                    |

---

#  Buenas prácticas aplicadas

El proyecto aplica algunas buenas prácticas de desarrollo:

1. Separar responsabilidades en diferentes módulos.
2. Utilizar nombres descriptivos para archivos, clases, funciones y variables.
3. Validar los datos ingresados por el usuario.
4. Manejar errores mediante excepciones.
5. Utilizar un entorno virtual.
6. Registrar las dependencias en `requirements.txt`.
7. Utilizar variables de entorno para la configuración.
8. Documentar el funcionamiento del proyecto.
9. Evitar colocar toda la lógica de la aplicación en un único archivo.

---

# ▶ Guía rápida para ejecutar el proyecto

Para ejecutar el proyecto desde cero:

### 1. Clonar o descargar el proyecto

Ubicarse dentro de la carpeta:

```text
sistema_usuarios
```

### 2. Crear el entorno virtual

```bash
python -m venv venv
```

### 3. Activar el entorno virtual

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 5. Verificar el archivo `.env`

Debe contener:

```env
APP_NAME=Sistema Usuarios
APP_VERSION=1.0
ADMIN_USER=admin
```

### 6. Ejecutar el programa

```bash
python main.py
```

---

# Pruebas realizadas

Durante el desarrollo se realizaron diferentes pruebas para comprobar el funcionamiento del sistema.

## Prueba 1: Registrar usuario correctamente

```text
Nombre: Sebastian
Edad: 25
Resultado: Usuario registrado correctamente.
```

## Prueba 2: Nombre vacío

```text
Nombre: 
Resultado: Error: El nombre no puede estar vacío.
```

## Prueba 3: Nombre demasiado corto

```text
Nombre: Jo
Resultado: Error: El nombre debe tener al menos 3 caracteres.
```

## Prueba 4: Edad menor de 18

```text
Edad: 15
Resultado: Error: La edad debe ser de 18 años o más.
```

## Prueba 5: Edad mayor de 100

```text
Edad: 120
Resultado: Error: La edad no puede ser mayor de 100 años.
```

## Prueba 6: Edad con texto

```text
Edad: abc
Resultado: Se captura el error mediante ValueError.
```

## Prueba 7: Buscar usuario existente

```text
Usuario buscado: Sebastian
Resultado: Usuario encontrado.
```

## Prueba 8: Buscar usuario inexistente

```text
Usuario buscado: Pedro
Resultado: Usuario no encontrado.
```

---

#  Limitaciones del proyecto

Esta versión del sistema almacena los usuarios únicamente en memoria.

Esto significa que los usuarios registrados se mantienen mientras el programa está ejecutándose, pero se pierden cuando la aplicación se cierra.

El proyecto no utiliza una base de datos porque el objetivo principal de la actividad es practicar:

* Entornos virtuales.
* Dependencias.
* Variables de entorno.
* Módulos.
* Paquetes.
* Validaciones.
* Excepciones.
* Organización de proyectos Python.

Una versión futura podría incorporar una base de datos para guardar los usuarios de manera permanente.

---


# Conclusión

El desarrollo del **Sistema Modular de Configuración y Gestión de Usuarios** permitió aplicar diferentes conceptos fundamentales de Python y de la organización de proyectos de software.

Se implementó un entorno virtual utilizando `venv`, se gestionaron las dependencias mediante `pip` y se generó el archivo `requirements.txt`.

También se utilizaron variables de entorno mediante el archivo `.env` y la librería `python-dotenv`, permitiendo separar la configuración del código principal.

La aplicación fue dividida en módulos y paquetes para separar las responsabilidades. El módulo `gestor.py` se encarga de la gestión de usuarios, `validaciones.py` controla los datos ingresados y `settings.py` administra la configuración de la aplicación.

Finalmente, se implementó el manejo de excepciones y validaciones para evitar errores durante la ejecución del programa.

La estructura modular facilita la comprensión, el mantenimiento y la futura ampliación del sistema.
