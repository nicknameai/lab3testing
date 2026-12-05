import pytest


@pytest.fixture
def driver(driver):
    # Фиксированный размер нужен для hover и перетаскивания.
    driver.set_window_size(1280, 900)
    return driver
