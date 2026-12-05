from selenium.webdriver.common.by import By


class AddRemovePage:
    ADD = (By.CSS_SELECTOR, "button[onclick='addElement()']")
    DELETE = (By.CSS_SELECTOR, "#elements button")

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url

    def open(self):
        self.driver.get(f"{self.base_url}/add_remove_elements/")
        return self

    def add(self, count=1):
        for _ in range(count):
            self.driver.find_element(*self.ADD).click()
        return self

    def delete_last(self):
        self.driver.find_elements(*self.DELETE)[-1].click()
        return self

    def count(self):
        return len(self.driver.find_elements(*self.DELETE))
