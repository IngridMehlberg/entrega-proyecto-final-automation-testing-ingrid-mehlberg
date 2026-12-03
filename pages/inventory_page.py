
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from pages.cart_page import CartPage


class InventoryPage:
    """
    Page Object correspondiente al catálogo de productos de SauceDemo.
    Centraliza los localizadores y las acciones disponibles sobre el inventario.
    """

    # ==========================================
    # LOCALIZADORES (LOCATORS)
    # ==========================================

    # Título y productos
    TITLE = (By.CLASS_NAME, "title")
    ITEMS = (By.CLASS_NAME, "inventory_item")
    FIRST_ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    FIRST_ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")

    # Botones y carrito
    ADD_BUTTONS = (By.CSS_SELECTOR, "button[data-test*='add-to-cart']")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    # Menú y filtros
    BURGER_MENU = (By.ID, "react-burger-menu-btn")
    SORT_CONTAINER = (By.CLASS_NAME, "product_sort_container")

    # ==========================================
    # CONSTRUCTOR
    # ==========================================

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # ==========================================
    # CONSULTAS (GETTERS)
    # ==========================================

    def obtener_titulo(self) -> str:
        """Obtiene el título principal del catálogo."""
        elemento = self.wait.until(
            EC.visibility_of_element_located(self.TITLE)
        )
        return elemento.text

    def cantidad_productos(self) -> int:
        """Retorna la cantidad de productos visibles en el catálogo."""
        productos = self.wait.until(
            EC.visibility_of_all_elements_located(self.ITEMS)
        )
        return len(productos)

    def obtener_datos_primer_producto(self) -> tuple[str, str]:
        """Retorna el nombre y el precio del primer producto."""
        nombre = self.wait.until(
            EC.visibility_of_element_located(self.FIRST_ITEM_NAME)
        ).text

        precio = self.wait.until(
            EC.visibility_of_element_located(self.FIRST_ITEM_PRICE)
        ).text

        return nombre, precio

    def controles_presentes(self) -> bool:
        """Verifica que el menú y el selector de orden estén visibles."""
        try:
            menu = self.wait.until(
                EC.visibility_of_element_located(self.BURGER_MENU)
            )

            filtro = self.wait.until(
                EC.visibility_of_element_located(self.SORT_CONTAINER)
            )

            return menu.is_displayed() and filtro.is_displayed()

        except TimeoutException:
            return False

    def obtener_contador_carrito(self) -> int:
        """Devuelve la cantidad de productos indicada en el carrito."""
        try:
            badge = self.wait.until(
                EC.visibility_of_element_located(self.CART_BADGE)
            )
            return int(badge.text)

        except TimeoutException:
            return 0

    # ==========================================
    # ACCIONES (ACTIONS)
    # ==========================================

    def agregar_primer_producto(self):
        """Agrega al carrito el primer producto disponible."""
        botones = self.wait.until(
            EC.presence_of_all_elements_located(self.ADD_BUTTONS)
        )

        self.wait.until(
            EC.element_to_be_clickable(self.ADD_BUTTONS)
        )

        botones[0].click()
        return self

    # ==========================================
    # NAVEGACIÓN (NAVIGATION)
    # ==========================================

    def ir_al_carrito(self) -> CartPage:
        """Navega al carrito y retorna su Page Object."""
        enlace = self.wait.until(
            EC.element_to_be_clickable(self.CART_LINK)
        )

        enlace.click()

        return CartPage(self.driver)