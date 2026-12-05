from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    SUBMIT = (By.CSS_SELECTOR, "button[type='submit']")
    FLASH = (By.ID, "flash")

    def __init__(self, driver, base_url, timeout=10):
        self.driver = driver
        self.base_url = base_url
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)

    def open(self):
        self.driver.get(f"{self.base_url}/login")
        return self

    def fill_credentials(self, username, password):
        self.driver.find_element(*self.USERNAME).send_keys(username)
        self.driver.find_element(*self.PASSWORD).send_keys(password)
        return self

    def submit_invalid(self):
        self.driver.find_element(*self.SUBMIT).click()
        self.wait.until(EC.visibility_of_element_located(self.FLASH))
        return self

    def submit_valid(self):
        from labs.lab03.pages.secure_page import SecurePage

        self.driver.find_element(*self.SUBMIT).click()
        self.wait.until(EC.url_to_be(f"{self.base_url}/secure"))
        return SecurePage(self.driver, self.base_url, self.timeout)

    def message(self):
        return self.driver.find_element(*self.FLASH).text

    def url(self):
        return self.driver.current_url
