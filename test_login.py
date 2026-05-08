import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 🔗 Use your EC2 public IP
BASE_URL = "http://98.87.167.56"

# Test user credentials
TEST_NAME = "Test User"
TEST_EMAIL = "testuser_selenium@example.com"
TEST_PASSWORD = "testpass123"


def get_driver():
    """Create and return a headless Chrome driver."""
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(options=chrome_options)
    driver.implicitly_wait(5)
    return driver


class TestAuraStore(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        """Register a user once before all tests."""
        driver = get_driver()
        try:
            driver.get(f"{BASE_URL}/auth/register")
            driver.find_element(By.ID, "name-input").send_keys(TEST_NAME)
            driver.find_element(By.ID, "email-input").send_keys(TEST_EMAIL)
            driver.find_element(By.ID, "password-input").send_keys(TEST_PASSWORD)
            driver.find_element(By.ID, "register-btn").click()
            time.sleep(1)
        except Exception:
            pass  # User may already exist
        finally:
            driver.quit()

    def setUp(self):
        self.driver = get_driver()
        self.wait = WebDriverWait(self.driver, 10)

    def tearDown(self):
        self.driver.quit()

    # ─── TEST CASES ───────────────────────────────────────────────
    def test_01_home_page_loads(self):
        self.driver.get(BASE_URL)
        body = self.driver.find_element(By.TAG_NAME, "body")
        self.assertTrue(body.is_displayed())

    def test_02_home_page_title(self):
        self.driver.get(BASE_URL)
        title = self.driver.title
        self.assertTrue(len(title) > 0)

    def test_03_brand_visible(self):
        self.driver.get(BASE_URL)
        brand = self.driver.find_element(By.CLASS_NAME, "brand")
        self.assertTrue(brand.is_displayed())

    def test_04_navigation_links(self):
        self.driver.get(BASE_URL)
        self.assertTrue(self.driver.find_element(By.ID, "home-link").is_displayed())
        self.assertTrue(self.driver.find_element(By.ID, "products-link").is_displayed())

    def test_05_get_started_button(self):
        self.driver.get(BASE_URL)
        btn = self.driver.find_element(By.LINK_TEXT, "Get started")
        btn.click()
        time.sleep(1)
        self.assertIn("/auth/register", self.driver.current_url)

    def test_06_browse_products_button(self):
        self.driver.get(BASE_URL)
        btn = self.driver.find_element(By.LINK_TEXT, "Browse products")
        btn.click()
        time.sleep(1)
        self.assertIn("/products", self.driver.current_url)

    def test_07_products_page_loads(self):
        self.driver.get(f"{BASE_URL}/products")
        body = self.driver.find_element(By.TAG_NAME, "body")
        self.assertIn("product", body.text.lower())

    def test_08_register_page_loads(self):
        self.driver.get(f"{BASE_URL}/auth/register")
        form = self.driver.find_element(By.ID, "register-form")
        self.assertTrue(form.is_displayed())

    def test_09_register_form_fields(self):
        self.driver.get(f"{BASE_URL}/auth/register")
        self.assertTrue(self.driver.find_element(By.ID, "name-input").is_displayed())
        self.assertTrue(self.driver.find_element(By.ID, "email-input").is_displayed())
        self.assertTrue(self.driver.find_element(By.ID, "password-input").is_displayed())
        self.assertTrue(self.driver.find_element(By.ID, "register-btn").is_displayed())

    def test_10_register_empty_form(self):
        self.driver.get(f"{BASE_URL}/auth/register")
        self.driver.find_element(By.ID, "register-btn").click()
        time.sleep(1)
        body_text = self.driver.find_element(By.TAG_NAME, "body").text
        self.assertTrue("fill" in body_text.lower() or "required" in body_text.lower())

    def test_11_register_duplicate_email(self):
        self.driver.get(f"{BASE_URL}/auth/register")
        self.driver.find_element(By.ID, "name-input").send_keys("Another User")
        self.driver.find_element(By.ID, "email-input").send_keys(TEST_EMAIL)
        self.driver.find_element(By.ID, "password-input").send_keys("anypassword")
        self.driver.find_element(By.ID, "register-btn").click()
        time.sleep(1)
        body_text = self.driver.find_element(By.TAG_NAME, "body").text
        self.assertTrue("already" in body_text.lower() or "registered" in body_text.lower())

    def test_12_login_page_loads(self):
        self.driver.get(f"{BASE_URL}/auth/login")
        form = self.driver.find_element(By.ID, "login-form")
        self.assertTrue(form.is_displayed())

    def test_13_login_form_fields(self):
        self.driver.get(f"{BASE_URL}/auth/login")
        self.assertTrue(self.driver.find_element(By.ID, "email-input").is_displayed())
        self.assertTrue(self.driver.find_element(By.ID, "password-input").is_displayed())
        self.assertTrue(self.driver.find_element(By.ID, "login-btn").is_displayed())

    def test_14_login_wrong_credentials(self):
        self.driver.get(f"{BASE_URL}/auth/login")
        self.driver.find_element(By.ID, "email-input").send_keys("wrong@example.com")
        self.driver.find_element(By.ID, "password-input").send_keys("wrongpassword")
        self.driver.find_element(By.ID, "login-btn").click()
        time.sleep(1)
        body_text = self.driver.find_element(By.TAG_NAME, "body").text
        self.assertTrue("failed" in body_text.lower() or "error" in body_text.lower())

    def test_15_login_valid_credentials(self):
        self.driver.get(f"{BASE_URL}/auth/login")
        self.driver.find_element(By.ID, "email-input").send_keys(TEST_EMAIL)
        self.driver.find_element(By.ID, "password-input").send_keys(TEST_PASSWORD)
        self.driver.find_element(By.ID, "login-btn").click()
        time.sleep(1)
        self.assertIn("/dashboard", self.driver.current_url)


if __name__ == "__main__":
    unittest.main(verbosity=2)
