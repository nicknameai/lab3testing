from selenium.webdriver.common.by import By


def test_successful_login(driver, base_url):
    driver.get(f"{base_url}/login")
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.NAME, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    assert driver.current_url == f"{base_url}/secure"
    message = driver.find_element(By.ID, "flash").text
    assert "You logged into a secure area!" in message


def test_login_with_wrong_password(driver, base_url):
    driver.get(f"{base_url}/login")
    driver.find_element(By.NAME, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("wrong-password")
    driver.find_element(By.TAG_NAME, "button").click()
    message = driver.find_element(By.ID, "flash").text
    assert "Your password is invalid!" in message
    assert driver.current_url == f"{base_url}/login"


def test_login_with_empty_fields(driver, base_url):
    driver.get(f"{base_url}/login")
    driver.find_element(By.CLASS_NAME, "radius").click()
    message = driver.find_element(By.ID, "flash").text
    assert "Your username is invalid!" in message
    assert driver.current_url == f"{base_url}/login"


def test_login_and_logout(driver, base_url):
    driver.get(f"{base_url}/login")
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    assert driver.current_url == f"{base_url}/secure"
    driver.find_element(By.CSS_SELECTOR, "a[href='/logout']").click()
    assert driver.current_url == f"{base_url}/login"
    message = driver.find_element(By.ID, "flash").text
    assert "You logged out of the secure area!" in message


def test_select_and_clear_each_checkbox(driver, base_url):
    driver.get(f"{base_url}/checkboxes")
    checkboxes = driver.find_elements(
        By.CSS_SELECTOR, "input[type='checkbox']"
    )
    assert len(checkboxes) == 2
    for checkbox in checkboxes:
        if not checkbox.is_selected():
            checkbox.click()
        assert checkbox.is_selected()
        checkbox.click()
        assert not checkbox.is_selected()


def test_add_one_element(driver, base_url):
    driver.get(f"{base_url}/add_remove_elements/")
    # Кнопка добавления определяется по видимому тексту.
    driver.find_element(
        By.XPATH, "//button[normalize-space()='Add Element']"
    ).click()
    buttons = driver.find_elements(By.CLASS_NAME, "added-manually")
    assert len(buttons) == 1
    assert buttons[0].text == "Delete"


def test_delete_element(driver, base_url):
    driver.get(f"{base_url}/add_remove_elements/")
    driver.find_element(
        By.CSS_SELECTOR, "button[onclick='addElement()']"
    ).click()
    assert len(driver.find_elements(By.CSS_SELECTOR, "#elements button")) == 1
    driver.find_element(By.CLASS_NAME, "added-manually").click()
    assert driver.find_element(By.ID, "elements").text == ""


def test_add_multiple_elements(driver, base_url):
    driver.get(f"{base_url}/add_remove_elements/")
    for _ in range(4):
        driver.find_element(
            By.CSS_SELECTOR, "button[onclick='addElement()']"
        ).click()
    assert len(driver.find_elements(By.CSS_SELECTOR, "#elements button")) == 4
