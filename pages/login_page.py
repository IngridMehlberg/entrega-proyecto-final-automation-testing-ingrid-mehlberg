from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    """
    Page Object correspondiente a la pantalla de Login de SauceDemo.
    Centraliza los localizadores y las acciones disponibles sobre la página.
    """

    # URL
    URL = "https://www.saucedemo.com/"

    # Localizadores (Locators)
    USER_INPUT = (By.ID, "user-name")
    PASS_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    # Constructor
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Navegación
    def abrir(self):
        """Abre la página de login."""
        self.driver.get(self.URL)
        return self

    # Acciones sobre los campos
    def ingresar_usuario(self, usuario: str):
        """Completa el campo de usuario."""
        campo = self.wait.until(
            EC.visibility_of_element_located(self.USER_INPUT)
        )
        campo.clear()
        campo.send_keys(usuario)
        return self

    def ingresar_password(self, password: str):
        """Completa el campo de contraseña."""
        campo = self.wait.until(
            EC.visibility_of_element_located(self.PASS_INPUT)
        )
        campo.clear()
        campo.send_keys(password)
        return self

    # Acciones sobre botones
    def click_login(self):
        """Hace clic en el botón de login."""
        boton = self.wait.until(
            EC.element_to_be_clickable(self.LOGIN_BUTTON)
        )
        boton.click()
        return self

    # Flujos de negocio
    def login(self, usuario: str, password: str):
        """Realiza el proceso completo de login."""
        self.ingresar_usuario(usuario)
        self.ingresar_password(password)
        self.click_login()
        return self

    # Consultas / Validaciones
    def obtener_mensaje_error(self) -> str:
        """Obtiene el texto del mensaje de error."""
        elemento = self.wait.until(
            EC.visibility_of_element_located(self.ERROR_MESSAGE)
        )
        return elemento.text

    def esta_error_visible(self) -> bool:
        """Verifica si el mensaje de error está visible."""
        try:
            self.wait.until(
                EC.visibility_of_element_located(self.ERROR_MESSAGE)
            )
            return True

        except TimeoutException:
            return False