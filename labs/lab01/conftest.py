import pytest


@pytest.fixture
def driver(driver):
    driver.implicitly_wait(5)
    return driver
