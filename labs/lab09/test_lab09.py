import pytest
from selene import be, have

from labs.lab09.pages.add_remove_page import AddRemovePage
from labs.lab09.pages.login_page import LoginPage


def test_successful_login(browser):
    browser.open("/login")
    browser.element("#username").type("tomsmith")
    browser.element("#password").type("SuperSecretPassword!")
    browser.element("button[type='submit']").click()
    browser.element("#flash").should(
        have.text("You logged into a secure area!")
    )
    browser.should(have.url(f"{browser.config.base_url}/secure"))


def test_login_with_wrong_password(browser):
    browser.open("/login")
    browser.element("#username").type("tomsmith")
    browser.element("#password").type("wrong-password")
    browser.element("button[type='submit']").click()
    browser.element("#flash").should(have.text("Your password is invalid!"))
    browser.should(have.url(f"{browser.config.base_url}/login"))


def test_select_and_clear_each_checkbox(browser):
    browser.open("/checkboxes")
    checkboxes = browser.all("input[type='checkbox']").should(have.size(2))
    for index in range(2):
        checkbox = checkboxes[index]
        if not checkbox.matching(be.selected):
            checkbox.click()
        checkbox.should(be.selected).click().should(be.not_.selected)


@pytest.mark.parametrize("example", [1, 2], ids=["hidden", "created"])
def test_hello_world_after_loading(browser, example):
    browser.open(f"/dynamic_loading/{example}")
    browser.element("#start button").click()
    browser.element("#finish").should(be.visible).should(
        have.text("Hello World!")
    )


def test_login_and_logout_with_page_object(browser):
    secure = LoginPage(browser).open().login(
        "tomsmith", "SuperSecretPassword!"
    )
    secure.message().should(have.text("You logged into a secure area!"))
    login = secure.logout()
    login.message().should(have.text("You logged out of the secure area!"))
    browser.should(have.url(f"{browser.config.base_url}/login"))


def test_add_three_elements_with_page_object(browser):
    page = AddRemovePage(browser).open().add(3)
    page.elements().should(have.size(3))


def test_delete_last_element_with_page_object(browser):
    page = AddRemovePage(browser).open().add(3)
    page.elements().should(have.size(3))
    page.delete_last().elements().should(have.size(2))
