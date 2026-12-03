
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    """
    Page Object correspondiente al carrito de compras de SauceDemo.
    Centraliza los localizadores y las consultas sobre los productos agregados.
    """

    # ==========================================
    # LOCALIZADORES (LOCATORS)
    # ==========================================

    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")

    # ==========================================
    # CONSTRUCTOR
    # ==========================================

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

        # Verifica que se haya accedido a la página del carrito
        self.wait.until(
            EC.url_contains("cart.html")
        )

    # ==========================================
    # CONSULTAS (GETTERS)
    # ==========================================

    def obtener_cantidad_items(self) -> int:
        """Retorna la cantidad de productos en el carrito."""
        elementos = self.driver.find_elements(*self.CART_ITEMS)
        return len(elementos)

    def obtener_nombres_items(self) -> list[str]:
        """Retorna una lista con los nombres de los productos del carrito."""
        elementos = self.driver.find_elements(*self.ITEM_NAMES)

        return [
            item.text
            for item in elementos
        ]