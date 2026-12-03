
# ============================================================
# IMPORTACIONES
# ============================================================

import os
from datetime import datetime

import pytest

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


# ============================================================
# FIXTURES
# ============================================================

@pytest.fixture(scope="function")
def driver(request):
    """
    Inicializa el navegador Chrome antes de cada test
    y lo cierra al finalizar.
    """

    # Configuración del navegador
    opciones = Options()
    opciones.add_argument("--start-maximized")
    opciones.add_argument("--disable-extensions")
    opciones.add_argument("--no-sandbox")
    opciones.add_argument("--disable-dev-shm-usage")

    # Inicialización del WebDriver
    servicio = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(
        service=servicio,
        options=opciones
    )

    # Entrega el driver al test
    yield driver

    # Cierre del navegador
    driver.quit()


# ============================================================
# HOOKS DE PYTEST
# ============================================================

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Toma una captura de pantalla cuando un test falla
    y la adjunta al reporte HTML.
    """

    outcome = yield
    report = outcome.get_result()

    extra = getattr(report, "extra", [])

    # Verifica si el test falló durante su ejecución
    if report.when == "call" and report.failed:

        driver = item.funcargs.get("driver", None)

        if driver:

            # Creación de la carpeta de capturas
            carpeta_screens = os.path.join("reports", "screens")
            os.makedirs(carpeta_screens, exist_ok=True)

            # Generación del nombre del archivo
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre_archivo = f"{item.name}_{timestamp}.png"

            ruta_screen = os.path.join(
                carpeta_screens,
                nombre_archivo
            )

            # Captura de pantalla
            driver.save_screenshot(ruta_screen)

            # Adjuntar captura al reporte HTML
            pytest_html = item.config.pluginmanager.getplugin("html")

            if pytest_html is not None:
                html = f'<div></div>'

                extra.append(
                    pytest_html.extras.html(html)
                )

            report.extra = extra