from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# pip install selenium webdriver-manager
# pip install pytest

# pytest -s -v .\test_carrito.py


"""
Plantilla de acciones:
click:
self.wait.until(EC.element_to_be_clickable((By.XPATH, "LOCATOR AQUÍ"))).click()

escribir texto:
self.wait.until(EC.element_to_be_clickable((By.XPATH, "LOCATOR AQUÍ"))).send_keys("TEXTO A ENVIAR")

capturar texto de elemento:
texto_capturado = self.wait.until(EC.visibility_of_element_located((By.XPATH, "LOCATOR AQUI")))
texto_capturado = texto_capturado.text
"""

BASE_URL = "http://localhost/Pollos/SQA-1-2026-EscalanteDiego-Final/public"


class TestCarrito:
    def setup_method(self):  # precondicion para cada test
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get(f"{BASE_URL}/")
        self.wait = WebDriverWait(self.driver, 60)

    def teardown_method(self):  # postcondicion para cada test
        self.driver.quit()

    # ── Método auxiliar para iniciar sesión (se reutiliza en cada test) ──
    def _login(self):
        self.driver.get(f"{BASE_URL}/login.php")
        self.wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@id='correo']"))).send_keys("cliente@example.com")
        self.wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@id='contrasena']"))).send_keys("12345678")
        self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@id='btnLogin']"))).click()
        # Esperar a que redirija al index (rol 2 = cliente redirige a index.php)
        self.wait.until(EC.url_contains("index.php"))
        time.sleep(1)

    # ══════════════════════════════════════════════════════════════════════
    # TEST 1: Agregar un producto al carrito desde el catálogo
    # ══════════════════════════════════════════════════════════════════════
    def test_agregar_producto_al_carrito(self):
        # Step 1: Iniciar sesión
        self._login()

        # Step 2: Ir al catálogo
        self.driver.get(f"{BASE_URL}/catalogo.php")
        time.sleep(2)  # Esperar a que carguen los productos dinámicamente

        # Step 3: Esperar a que aparezca al menos un producto y hacer click en "Añadir al carrito"
        self.wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@id='productos']//button[contains(@class,'btn')]"))).click()
        time.sleep(2)  # Esperar respuesta del servidor

        # Step 4: Verificar el mensaje de éxito
        actual = self.wait.until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'alerta-exito')]")))
        actual = actual.text

        esperado = "Producto agregado correctamente."

        print(f"++++ ACTUAL CAPTURADO: {actual}")
        assert actual == esperado, f"Error: se esperaba '{esperado}' pero se obtuvo '{actual}'"