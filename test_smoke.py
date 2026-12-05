from selenium.webdriver.common.by import By


def test_home_page_heading(driver, base_url):
    driver.get(base_url)
    heading = driver.find_element(By.TAG_NAME, "h1").text
    assert heading == "Welcome to the-internet"
