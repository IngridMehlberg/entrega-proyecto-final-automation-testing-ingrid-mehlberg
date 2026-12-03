
# Proyecto Final de Automatización de Pruebas

## Descripción del proyecto

El objetivo de este proyecto es desarrollar un framework de automatización de pruebas utilizando Python, Selenium y Pytest.

Se realizaron pruebas de interfaz de usuario (UI) sobre la plataforma SauceDemo y pruebas de servicios API REST utilizando JSONPlaceholder.

El proyecto incorpora el patrón Page Object Model (POM), pruebas basadas en datos externos mediante archivos CSV, registro de eventos con Logging y generación de reportes HTML con capturas de pantalla ante fallos.

---

## Tecnologías utilizadas

- **Lenguaje:** Python 3.13+
- **Framework de testing:** Pytest
- **Automatización web:** Selenium WebDriver y WebDriver Manager
- **Pruebas de API:** Requests
- **Patrón de diseño:** Page Object Model (POM)
- **Gestión de datos de prueba:** CSV (Data-Driven Testing)
- **Reportes:** Pytest-HTML
- **Registro de eventos:** Logging de Python
- **Control de versiones:** Git y GitHub

---

## Pruebas realizadas

### 1. Pruebas de interfaz de usuario (UI)

Las pruebas se realizaron sobre la plataforma SauceDemo utilizando Selenium WebDriver.

- **Login Data-Driven:** Se validan diferentes escenarios de inicio de sesión utilizando datos de un archivo CSV. Se contemplan credenciales válidas, usuarios bloqueados, credenciales incorrectas y campos obligatorios vacíos.
- **Catálogo de productos:** Se verifica que el catálogo cargue correctamente, que existan productos y que los controles principales estén visibles.
- **Detalle del primer producto:** Se comprueba que el primer producto tenga un nombre y un precio válido.
- **Agregar producto al carrito:** Se verifica que al agregar un producto se actualice correctamente el contador del carrito.
- **Verificar producto en el carrito:** Se comprueba que el producto agregado aparezca correctamente en la pantalla del carrito.

### 2. Pruebas de API REST

Las pruebas se realizaron utilizando la API de JSONPlaceholder y la librería Requests.

- **GET /posts:** Verifica que la respuesta tenga código HTTP 200, que los datos devueltos sean una lista y que los registros contengan los campos esperados.
- **POST /posts:** Comprueba la creación de un nuevo post, validando el código HTTP 201 y los datos enviados en la respuesta.
- **DELETE /posts/1:** Verifica la eliminación de un post existente mediante el código de respuesta HTTP 200.

---

## Estructura del proyecto

```text
proyecto-final-automation-testing/
│
├── datos/
│   └── usuarios_login.csv          # Datos para las pruebas de login
│
├── logs/
│   └── suite.log                   # Registro de ejecución de las pruebas
│
├── pages/
│   ├── __init__.py
│   ├── login_page.py               # Página de inicio de sesión
│   ├── inventory_page.py           # Página del catálogo de productos
│   └── cart_page.py                # Página del carrito de compras
│
├── reports/
│   ├── screens/                    # Capturas de pantalla ante fallos
│   └── reporte_final.html          # Reporte de ejecución
│
├── tests/
│   ├── __init__.py
│   ├── test_saucedemo.py            # Pruebas de interfaz de usuario
│   └── test_api.py                  # Pruebas de API REST
│
├── utils/
│   ├── __init__.py
│   └── logger.py                   # Configuración del logger
│
├── conftest.py                     # Fixtures y capturas ante fallos
├── pytest.ini                      # Configuración de Pytest
├── requirements.txt                # Dependencias del proyecto
└── README.md                       # Documentación del proyecto
```

---

## Instalación y configuración

### 1. Clonar el repositorio

```bash
git clone https://github.com/IngridMehlberg/entrega-proyecto-final-automation-testing-ingrid-mehlberg
cd proyecto-final-automation-testing
```

### 2. Crear el entorno virtual

```bash
python -m venv venv
```

### 3. Activar el entorno virtual

En Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
source venv/bin/activate
```

### 4. Instalar las dependencias

```bash
pip install -r requirements.txt
```

---

## Ejecución de las pruebas

Para ejecutar todos los tests:

```bash
pytest
```

Para ejecutar únicamente las pruebas de interfaz:

```bash
pytest -m ui
```

Para ejecutar únicamente las pruebas de API:

```bash
pytest -m api
```

Para ejecutar las pruebas y generar un reporte HTML:

```bash
pytest --html=reports/reporte_final.html --self-contained-html
```

---

## Reportes y registros

El proyecto cuenta con diferentes mecanismos para consultar los resultados de las ejecuciones:

**Reporte HTML**

Se genera mediante Pytest-HTML y permite visualizar los resultados de cada prueba, incluyendo su estado y los detalles de ejecución.

**Capturas de pantalla**

Cuando una prueba de interfaz falla, se toma automáticamente una captura de pantalla del navegador. Las imágenes se almacenan en `reports/screens/`.

**Archivo de logs**

El archivo `logs/suite.log` registra información sobre la ejecución de las pruebas, incluyendo las acciones realizadas, las peticiones enviadas y los códigos de respuesta recibidos.