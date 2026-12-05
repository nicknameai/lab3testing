import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.parametrize(
    "button,alert_text,action,text,result",
    [
        ("jsAlert()", "I am a JS Alert", "accept", None,
         "You successfully clicked an alert"),
        ("jsConfirm()", "I am a JS Confirm", "accept", None,
         "You clicked: Ok"),
        ("jsConfirm()", "I am a JS Confirm", "dismiss", None,
         "You clicked: Cancel"),
        ("jsPrompt()", "I am a JS prompt", "accept", "Учебный текст",
         "You entered: Учебный текст"),
        ("jsPrompt()", "I am a JS prompt", "dismiss", None,
         "You entered: null"),
        ("jsPrompt()", "I am a JS prompt", "accept", "",
         "You entered:"),
    ],
    ids=["alert-accept", "confirm-accept", "confirm-cancel",
         "prompt-text", "prompt-cancel", "prompt-empty"],
)
def test_javascript_dialog(
    driver, wait, base_url, button, alert_text, action, text, result
):
    driver.get(f"{base_url}/javascript_alerts")
    locator = (By.CSS_SELECTOR, f"button[onclick='{button}']")
    driver.find_element(*locator).click()
    # Ждём настоящий диалог браузера, затем проверяем его текст.
    wait.until(EC.alert_is_present())
    alert = driver.switch_to.alert
    assert alert.text == alert_text
    if text is not None:
        alert.send_keys(text)
    if action == "accept":
        alert.accept()
    else:
        alert.dismiss()
    # После обработки диалога исходная страница снова доступна.
    wait.until(EC.element_to_be_clickable(locator))
    assert driver.find_element(By.ID, "result").text == result
    assert driver.find_element(By.TAG_NAME, "h3").text == "JavaScript Alerts"


def test_type_and_clear_text_inside_iframe(driver, wait, base_url):
    driver.get(f"{base_url}/iframe")
    try:
        # TinyMCE создаёт iframe асинхронно; имя может зависеть от версии.
        wait.until(EC.frame_to_be_available_and_switch_to_it(
            (By.CSS_SELECTOR, ".tox-edit-area iframe")
        ))
        # Если редактор недоступен, не включаем его искусственно.
        wait.until(
            lambda browser: browser.find_element(
                By.ID, "tinymce"
            ).get_attribute("contenteditable") == "true",
            message="Редактор TinyMCE на стенде не доступен для ввода",
        )
        editor = driver.find_element(By.ID, "tinymce")
        editor.click()
        editor.send_keys(Keys.CONTROL, "a")
        editor.send_keys(Keys.DELETE)
        editor.send_keys("Текст внутри фрейма")
        assert driver.find_element(By.ID, "tinymce").text == (
            "Текст внутри фрейма"
        )
        editor.send_keys(Keys.CONTROL, "a")
        editor.send_keys(Keys.DELETE)
        assert driver.find_element(By.ID, "tinymce").text == ""
    finally:
        driver.switch_to.default_content()
    heading = driver.find_element(By.CSS_SELECTOR, ".example h3").text
    assert heading == "An iFrame containing the TinyMCE WYSIWYG Editor"


def test_open_and_close_child_windows(driver, wait, base_url):
    driver.get(f"{base_url}/windows")
    original = driver.current_window_handle
    children = []
    try:
        for _ in range(2):
            before = set(driver.window_handles)
            driver.find_element(By.LINK_TEXT, "Click Here").click()
            # Ждём новый дескриптор без предположений о порядке окон.
            wait.until(EC.new_window_is_opened(list(before)))
            new_handles = set(driver.window_handles) - before
            assert len(new_handles) == 1
            children.append(new_handles.pop())
        assert len(driver.window_handles) == 3
        for handle in children:
            driver.switch_to.window(handle)
            heading = wait.until(EC.visibility_of_element_located(
                (By.TAG_NAME, "h3")
            ))
            assert heading.text == "New Window"
            assert driver.title == "New Window"
            driver.close()
        driver.switch_to.window(original)
        assert driver.window_handles == [original]
        assert driver.find_element(By.TAG_NAME, "h3").text == (
            "Opening a new window"
        )
    finally:
        for handle in driver.window_handles:
            if handle != original:
                driver.switch_to.window(handle)
                driver.close()
        driver.switch_to.window(original)
