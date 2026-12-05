import pytest

from labs.lab03.pages.add_remove_page import AddRemovePage
from labs.lab03.pages.login_page import LoginPage


@pytest.fixture
def login_page(driver, base_url, settings):
    return LoginPage(driver, base_url, settings.timeout)


@pytest.fixture
def add_remove_page(driver, base_url):
    return AddRemovePage(driver, base_url)
