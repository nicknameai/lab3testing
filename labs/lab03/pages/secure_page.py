from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class SecurePage:
    LOGOUT = (By.CSS_SELECTOR, "a[href='/logout']")
    FLASH = (By.ID, "flash")

    def __init__(self, driver, base_url, timeout=10):
        self.driver = driver
        self.base_url = base_url
        self.timeout = timeout

    def message(self):
        return self.driver.find_element(*self.FLASH).text

    def url(self):
        return self.driver.current_url

    def logout(self):
        from labs.lab03.pages.login_page import LoginPage

        self.driver.find_element(*self.LOGOUT).click()
        WebDriverWait(self.driver, self.timeout).until(
            EC.url_to_be(f"{self.base_url}/login")
        )
        return LoginPage(self.driver, self.base_url, self.timeout)
