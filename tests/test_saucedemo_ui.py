
# ============================================================
# IMPORTACIONES
# ============================================================

import csv
import os

import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.logger import logger


# ============================================================
# CARGA DE DATOS DE PRUEBA
# ============================================================

def cargar_usuarios_csv():
    """Lee los datos de prueba desde el archivo CSV."""

    ruta_csv = os.path.join(
        os.path.dirname(__file__),
        "..",
        "datos",
        "usuarios_login.csv"
    )

    casos = []

    with open(ruta_csv, mode="r", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)

        for fila in lector:
            casos.append(
                (
                    fila["usuario"],
                    fila["password"],
                    fila["resultado_esperado"],
                    fila["mensaje_error"]
                )
            )

    return casos


# ============================================================
# TEST 1: DATA-DRIVEN LOGIN
# ============================================================

@pytest.mark.ui
@pytest.mark.parametrize(
    "usuario, password, resultado_esperado, mensaje_error",
    cargar_usuarios_csv()
)
def test_login_data_driven(
    driver,
    usuario,
    password,
    resultado_esperado,
    mensaje_error
):
    """
    Valida flujos de login válidos e inválidos
    desde un archivo CSV.
    """

    logger.info("Iniciando test de login para usuario: '%s'", usuario)

    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.login(usuario, password)

    if resultado_esperado == "ok":

        inventory_page = InventoryPage(driver)
        titulo = inventory_page.obtener_titulo()

        logger.info("Login exitoso. Título obtenido: '%s'", titulo)

        assert titulo == "Products"

    else:

        logger.info(
            "Validando mensaje de error para usuario inválido/bloqueado."
        )

        assert login_page.esta_error_visible() is True

        mensaje_obtenido = login_page.obtener_mensaje_error()

        logger.info(
            "Mensaje de error mostrado: '%s'",
            mensaje_obtenido
        )

        assert mensaje_error in mensaje_obtenido


# ============================================================
# TEST 2: CATÁLOGO DE PRODUCTOS Y CONTROLES VISIBLES
# ============================================================

@pytest.mark.ui
def test_catalogo_productos(driver):
    """Verifica que se muestren productos y que los controles estén presentes."""

    logger.info("Iniciando test de catálogo de productos.")

    LoginPage(driver).abrir().login(
        "standard_user",
        "secret_sauce"
    )

    inventory_page = InventoryPage(driver)

    cantidad = inventory_page.cantidad_productos()

    logger.info(
        "Cantidad de productos visibles en inventario: %d",
        cantidad
    )

    assert cantidad > 0
    assert inventory_page.controles_presentes() is True


# ============================================================
# TEST 3: DATOS DEL PRIMER PRODUCTO DEL CATÁLOGO
# ============================================================

@pytest.mark.ui
def test_detalle_primer_producto(driver):
    """Verifica que el primer producto tenga nombre y precio válidos."""

    logger.info("Iniciando test de verificación de datos del producto.")

    LoginPage(driver).abrir().login(
        "standard_user",
        "secret_sauce"
    )

    inventory_page = InventoryPage(driver)

    nombre, precio = inventory_page.obtener_datos_primer_producto()

    logger.info(
        "Primer producto: '%s' - Precio: '%s'",
        nombre,
        precio
    )

    assert len(nombre) > 0
    assert precio.startswith("$")


# ============================================================
# TEST 4: AGREGAR PRODUCTO AL CARRITO Y VERIFICAR CONTADOR
# ============================================================

@pytest.mark.ui
def test_agregar_producto_al_carrito(driver):
    """Verifica que el badge del carrito se incremente al agregar un ítem."""

    logger.info("Iniciando test para agregar producto al carrito.")

    LoginPage(driver).abrir().login(
        "standard_user",
        "secret_sauce"
    )

    inventory_page = InventoryPage(driver)

    inventory_page.agregar_primer_producto()

    contador = inventory_page.obtener_contador_carrito()

    logger.info(
        "Contador del badge del carrito tras agregar ítem: %d",
        contador
    )

    assert contador == 1


# ============================================================
# TEST 5: NAVEGACIÓN Y VERIFICACIÓN DE PRODUCTO EN EL CARRITO
# ============================================================

@pytest.mark.ui
def test_verificar_item_en_carrito(driver):
    """Navega al carrito y valida que el producto agregado esté presente."""

    logger.info("Iniciando test de verificación de ítem dentro del carrito.")

    LoginPage(driver).abrir().login(
        "standard_user",
        "secret_sauce"
    )

    inventory_page = InventoryPage(driver)

    nombre_agregado, _ = (
        inventory_page.obtener_datos_primer_producto()
    )

    inventory_page.agregar_primer_producto()

    cart_page = inventory_page.ir_al_carrito()

    logger.info(
        "Navegación al carrito completada. Validando contenido."
    )

    assert cart_page.obtener_cantidad_items() == 1

    assert nombre_agregado in cart_page.obtener_nombres_items()