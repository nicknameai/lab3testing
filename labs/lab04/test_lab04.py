import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


LOGIN_CASES = [
    ("tomsmith", "SuperSecretPassword!", "/secure",
     "You logged into a secure area!"),
    ("tomsmith", "wrong", "/login", "Your password is invalid!"),
    ("unknown-user", "SuperSecretPassword!", "/login",
     "Your username is invalid!"),
    ("", "SuperSecretPassword!", "/login", "Your username is invalid!"),
    ("tomsmith", "", "/login", "Your password is invalid!"),
]


@pytest.mark.parametrize(
    "username,password,path,message", LOGIN_CASES,
    ids=["valid", "wrong-password", "unknown-user", "empty-user",
         "empty-password"],
)
def test_login_cases(
    driver, wait, base_url, username, password, path, message
):
    driver.get(f"{base_url}/login")
    driver.find_element(By.ID, "username").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    flash = wait.until(EC.visibility_of_element_located((By.ID, "flash")))
    assert message in flash.text
    assert driver.current_url == f"{base_url}{path}"


@pytest.mark.parametrize(
    "index,selected", [(0, True), (0, False), (1, True), (1, False)],
    ids=["first-checked", "first-unchecked", "second-checked",
         "second-unchecked"],
)
def test_checkbox_states(driver, base_url, index, selected):
    driver.get(f"{base_url}/checkboxes")
    checkbox = driver.find_elements(
        By.CSS_SELECTOR, "input[type='checkbox']"
    )[index]
    if checkbox.is_selected() != selected:
        checkbox.click()
    assert checkbox.is_selected() == selected


@pytest.mark.parametrize(
    "code,expected_text",
    [(200, "This page returned a 200 status code."),
     (404, "This page returned a 404 status code."),
     (500, "This page returned a 500 status code.")],
    ids=["http-200", "http-404", "http-500"],
)
def test_status_code_page(driver, base_url, code, expected_text):
    driver.get(f"{base_url}/status_codes/{code}")
    assert driver.find_element(By.TAG_NAME, "h3").text == "Status Codes"
    text = driver.find_element(By.CSS_SELECTOR, ".example p").text
    assert expected_text in text
