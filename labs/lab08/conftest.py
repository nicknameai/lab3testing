import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def broken_images(driver, wait, base_url):
    driver.get(f"{base_url}/broken_images")
    wait.until(EC.visibility_of_element_located(
        (By.CSS_SELECTOR, ".example h3")
    ))
    # complete означает завершение загрузки, включая ошибку изображения.
    wait.until(lambda browser: browser.execute_script("""
        const images = [...document.querySelectorAll('.example img')];
        return images.length === 3 && images.every(image => image.complete);
    """))
    return driver
