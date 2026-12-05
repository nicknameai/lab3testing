class AddRemovePage:
    ADD = "button[onclick='addElement()']"
    DELETE = "#elements button"

    def __init__(self, browser):
        self.browser = browser

    def open(self):
        self.browser.open("/add_remove_elements/")
        return self

    def add(self, count=1):
        for _ in range(count):
            self.browser.element(self.ADD).click()
        return self

    def delete_last(self):
        self.browser.all(self.DELETE)[-1].click()
        return self

    def elements(self):
        return self.browser.all(self.DELETE)
