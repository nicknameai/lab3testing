import pytest
from selenium.webdriver.support.ui import WebDriverWait


@pytest.fixture
def wait(driver):
    driver.implicitly_wait(0)
    return WebDriverWait(driver, 10)
