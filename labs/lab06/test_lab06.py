import pytest
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


def test_initial_placeholder(driver, base_url):
    driver.get(f"{base_url}/dropdown")
    dropdown = Select(driver.find_element(By.ID, "dropdown"))
    assert dropdown.first_selected_option.text == "Please select an option"
    assert dropdown.first_selected_option.get_attribute("value") == ""
    assert not dropdown.first_selected_option.is_enabled()
    assert not dropdown.is_multiple


@pytest.mark.parametrize(
    "value,label", [("1", "Option 1"), ("2", "Option 2")],
    ids=["option-1", "option-2"],
)
def test_select_option(driver, base_url, value, label):
    driver.get(f"{base_url}/dropdown")
    dropdown = Select(driver.find_element(By.ID, "dropdown"))
    dropdown.select_by_value(value)
    assert dropdown.first_selected_option.get_attribute("value") == value
    assert dropdown.first_selected_option.text == label
    assert len(dropdown.all_selected_options) == 1


@pytest.mark.parametrize(
    "first,second", [("1", "2"), ("2", "1")],
    ids=["first-to-second", "second-to-first"],
)
def test_new_choice_replaces_previous_selection(
    driver, base_url, first, second
):
    driver.get(f"{base_url}/dropdown")
    dropdown = Select(driver.find_element(By.ID, "dropdown"))
    dropdown.select_by_value(first)
    assert dropdown.first_selected_option.get_attribute("value") == first
    dropdown.select_by_value(second)
    assert dropdown.first_selected_option.get_attribute("value") == second
    assert len(dropdown.all_selected_options) == 1
    previous = next(option for option in dropdown.options
                    if option.get_attribute("value") == first)
    assert not previous.is_selected()


def test_refresh_resets_selection(driver, base_url):
    driver.get(f"{base_url}/dropdown")
    Select(driver.find_element(By.ID, "dropdown")).select_by_value("2")
    driver.refresh()
    dropdown = Select(driver.find_element(By.ID, "dropdown"))
    assert dropdown.first_selected_option.get_attribute("value") == ""
    assert dropdown.first_selected_option.text == "Please select an option"


def test_invalid_option_preserves_selected_value(driver, base_url):
    driver.get(f"{base_url}/dropdown")
    dropdown = Select(driver.find_element(By.ID, "dropdown"))
    dropdown.select_by_value("1")
    # Несуществующее значение отклоняет Select; состояние страницы не меняется.
    with pytest.raises(NoSuchElementException):
        dropdown.select_by_value("invalid-value")
    assert dropdown.first_selected_option.get_attribute("value") == "1"
    assert dropdown.first_selected_option.text == "Option 1"
