class LoginPage:
    USERNAME = "#username"
    PASSWORD = "#password"
    SUBMIT = "button[type='submit']"
    FLASH = "#flash"

    def __init__(self, browser):
        self.browser = browser

    def open(self):
        self.browser.open("/login")
        return self

    def login(self, username, password):
        self.browser.element(self.USERNAME).type(username)
        self.browser.element(self.PASSWORD).type(password)
        self.browser.element(self.SUBMIT).click()
        return SecurePage(self.browser)

    def message(self):
        return self.browser.element(self.FLASH)


class SecurePage:
    LOGOUT = "a[href='/logout']"
    FLASH = "#flash"

    def __init__(self, browser):
        self.browser = browser

    def message(self):
        return self.browser.element(self.FLASH)

    def logout(self):
        self.browser.element(self.LOGOUT).click()
        return LoginPage(self.browser)
