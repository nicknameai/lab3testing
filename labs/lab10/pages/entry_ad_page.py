from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class EntryAdPage:
    MODAL = (By.ID, "modal")
    CLOSE = (By.CSS_SELECTOR, "#modal .modal-footer p")
    TITLE = (By.CSS_SELECTOR, "#modal .modal-title h3")

    def __init__(self, driver, base_url, timeout):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, timeout)

    def open(self):
        self.driver.get(f"{self.base_url}/entry_ad")
        return self

    def wait_for_overlay(self):
        self.wait.until(EC.visibility_of_element_located(self.MODAL))
        return self

    def close(self):
        self.wait.until(EC.element_to_be_clickable(self.CLOSE)).click()
        self.wait.until(EC.invisibility_of_element_located(self.MODAL))
        # POST сохраняет закрытие в сессии; ждём ответа до обновления.
        self.wait.until(lambda driver: driver.execute_script(
            "return jQuery.active === 0"
        ))
        return self

    def refresh(self):
        self.driver.refresh()
        return self

    def is_visible(self):
        return self.driver.find_element(*self.MODAL).is_displayed()

    def title(self):
        return self.driver.find_element(*self.TITLE).text

    def stays_hidden(self):
        # Проверяем весь интервал ожидания, включая отложенный показ рекламы.
        try:
            self.wait.until(EC.visibility_of_element_located(self.MODAL))
        except TimeoutException:
            return True
        return False

    def clear_state(self):
        self.driver.delete_all_cookies()
        self.driver.execute_script(
            "localStorage.clear(); sessionStorage.clear();"
        )
        return self
