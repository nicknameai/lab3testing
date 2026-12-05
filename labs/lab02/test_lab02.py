import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.parametrize("example", [1, 2], ids=["hidden", "created"])
def test_hello_world_after_loading(driver, wait, base_url, example):
    driver.get(f"{base_url}/dynamic_loading/{example}")
    driver.find_element(By.CSS_SELECTOR, "#start button").click()
    # Ждём видимый результат, независимо от способа его появления.
    result = wait.until(EC.visibility_of_element_located((By.ID, "finish")))
    assert result.text == "Hello World!"


def test_result_is_hidden_until_loading_finishes(driver, wait, base_url):
    driver.get(f"{base_url}/dynamic_loading/1")
    assert not driver.find_element(By.ID, "finish").is_displayed()
    driver.find_element(By.CSS_SELECTOR, "#start button").click()
    # Ждём индикатор загрузки перед проверкой скрытого результата.
    wait.until(EC.visibility_of_element_located((By.ID, "loading")))
    assert not driver.find_element(By.ID, "finish").is_displayed()
    # Ждём окончания загрузки и появления результата.
    result = wait.until(EC.visibility_of_element_located((By.ID, "finish")))
    assert result.text == "Hello World!"


def test_remove_and_restore_checkbox(driver, wait, base_url):
    driver.get(f"{base_url}/dynamic_controls")
    locator = (By.CSS_SELECTOR, "#checkbox-example input[type='checkbox']")
    checkbox = driver.find_element(*locator)
    checkbox.click()
    assert checkbox.is_selected()
    driver.find_element(By.CSS_SELECTOR, "#checkbox-example button").click()
    # Ждём удаления исходного узла из DOM.
    wait.until(EC.staleness_of(checkbox))
    assert not driver.find_elements(*locator)
    # Ждём завершения операции Remove и доступности кнопки Add.
    button = wait.until(EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "#checkbox-example button")
    ))
    assert button.text == "Add"
    button.click()
    # Ищем новый чекбокс после его создания.
    restored = wait.until(EC.element_to_be_clickable(locator))
    assert not restored.is_selected()
    restored.click()
    assert restored.is_selected()


def test_enable_input_and_enter_text(driver, wait, base_url):
    driver.get(f"{base_url}/dynamic_controls")
    locator = (By.CSS_SELECTOR, "#input-example input")
    assert not driver.find_element(*locator).is_enabled()
    driver.find_element(By.CSS_SELECTOR, "#input-example button").click()
    # Поле уже есть в DOM: ждём его доступности для ввода.
    field = wait.until(EC.element_to_be_clickable(locator))
    field.send_keys("Учебный текст")
    assert field.get_attribute("value") == "Учебный текст"


def test_disable_input(driver, wait, base_url):
    driver.get(f"{base_url}/dynamic_controls")
    locator = (By.CSS_SELECTOR, "#input-example input")
    driver.find_element(By.CSS_SELECTOR, "#input-example button").click()
    # Ждём включения поля перед обратным действием.
    field = wait.until(EC.element_to_be_clickable(locator))
    field.send_keys("Сохранённый текст")
    # Ждём завершения операции Enable и доступности кнопки Disable.
    wait.until(EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "#input-example button")
    )).click()
    # Сообщение появляется после установки disabled у поля.
    wait.until(EC.text_to_be_present_in_element(
        (By.CSS_SELECTOR, "#input-example #message"), "It's disabled!"
    ))
    assert not driver.find_element(*locator).is_enabled()
    value = driver.find_element(*locator).get_attribute("value")
    assert value == "Сохранённый текст"
