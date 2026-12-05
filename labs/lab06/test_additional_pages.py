import pytest
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.parametrize(
    "index", [0, 1, 2], ids=["user-1", "user-2", "user-3"]
)
def test_hover_reveals_profile(driver, wait, base_url, index):
    driver.get(f"{base_url}/hovers")
    figure = driver.find_elements(By.CSS_SELECTOR, ".figure")[index]
    caption = figure.find_element(By.CSS_SELECTOR, ".figcaption")
    assert not caption.is_displayed()
    ActionChains(driver).move_to_element(figure).perform()
    # Ждём появления подписи при наведении на выбранного пользователя.
    wait.until(EC.visibility_of(caption))
    assert caption.find_element(By.TAG_NAME, "h5").text == (
        f"name: user{index + 1}"
    )
    profile = caption.find_element(By.TAG_NAME, "a")
    assert profile.get_dom_attribute("href") == f"/users/{index + 1}"
    heading = driver.find_element(By.TAG_NAME, "h3")
    ActionChains(driver).move_to_element(heading).perform()
    # После ухода курсора подпись должна снова скрыться.
    wait.until_not(EC.visibility_of(caption))
    assert not caption.is_displayed()


@pytest.mark.parametrize(
    "key,name",
    [(Keys.ESCAPE, "ESCAPE"), (Keys.TAB, "TAB"),
     (Keys.ARROW_UP, "UP"), (Keys.ARROW_DOWN, "DOWN"),
     (Keys.ARROW_LEFT, "LEFT"), (Keys.ARROW_RIGHT, "RIGHT")],
    ids=["escape", "tab", "up", "down", "left", "right"],
)
def test_key_press_is_displayed(driver, wait, base_url, key, name):
    driver.get(f"{base_url}/key_presses")
    driver.find_element(By.ID, "target").send_keys(key)
    expected = f"You entered: {name}"
    # Обработчик keydown выводит имя последней нажатой клавиши.
    wait.until(EC.text_to_be_present_in_element((By.ID, "result"), expected))
    assert driver.find_element(By.ID, "result").text == expected


@pytest.mark.parametrize(
    "value", ["0", "42", "-12"], ids=["zero", "positive", "negative"]
)
def test_enter_number(driver, base_url, value):
    driver.get(f"{base_url}/inputs")
    field = driver.find_element(By.CSS_SELECTOR, "input[type='number']")
    field.send_keys(value)
    assert field.get_attribute("value") == value


def test_number_input_rejects_letters(driver, base_url):
    driver.get(f"{base_url}/inputs")
    field = driver.find_element(By.CSS_SELECTOR, "input[type='number']")
    field.send_keys("abcXYZ")
    # Нативное числовое поле не предоставляет буквенную строку как value.
    assert field.get_attribute("value") == ""
    assert field.get_attribute("type") == "number"


def test_move_slider_to_requested_value(driver, wait, base_url):
    driver.get(f"{base_url}/horizontal_slider")
    slider = driver.find_element(By.CSS_SELECTOR, "input[type='range']")
    slider.send_keys(Keys.HOME)
    for _ in range(7):
        slider.send_keys(Keys.ARROW_RIGHT)
    # Шаг ползунка 0.5: семь шагов от минимума дают 3.5.
    wait.until(EC.text_to_be_present_in_element((By.ID, "range"), "3.5"))
    assert float(slider.get_attribute("value")) == 3.5
    assert driver.find_element(By.ID, "range").text == "3.5"


def test_drag_and_drop_swaps_columns(driver, wait, base_url):
    driver.get(f"{base_url}/drag_and_drop")
    source = driver.find_element(By.ID, "column-a")
    target = driver.find_element(By.ID, "column-b")
    assert source.find_element(By.TAG_NAME, "header").text == "A"
    assert target.find_element(By.TAG_NAME, "header").text == "B"
    ActionChains(driver).drag_and_drop(source, target).perform()
    # После drop содержимое колонок меняется, заголовки ищутся заново.
    wait.until(EC.text_to_be_present_in_element(
        (By.CSS_SELECTOR, "#column-a header"), "B"
    ))
    assert driver.find_element(By.CSS_SELECTOR, "#column-a header").text == "B"
    assert driver.find_element(By.CSS_SELECTOR, "#column-b header").text == "A"
