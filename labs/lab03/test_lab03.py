def test_successful_login(login_page, base_url):
    secure = login_page.open().fill_credentials(
        "tomsmith", "SuperSecretPassword!"
    ).submit_valid()
    assert secure.url() == f"{base_url}/secure"
    assert "You logged into a secure area!" in secure.message()


def test_login_with_wrong_password(login_page, base_url):
    page = login_page.open().fill_credentials(
        "tomsmith", "wrong-password"
    ).submit_invalid()
    assert "Your password is invalid!" in page.message()
    assert page.url() == f"{base_url}/login"


def test_login_with_empty_fields(login_page):
    page = login_page.open().fill_credentials("", "").submit_invalid()
    assert "Your username is invalid!" in page.message()


def test_login_and_logout(login_page, base_url):
    secure = login_page.open().fill_credentials(
        "tomsmith", "SuperSecretPassword!"
    ).submit_valid()
    assert "You logged into a secure area!" in secure.message()
    page = secure.logout()
    assert page.url() == f"{base_url}/login"
    assert "You logged out of the secure area!" in page.message()


def test_add_three_elements(add_remove_page):
    page = add_remove_page.open().add(3)
    assert page.count() == 3


def test_delete_last_element(add_remove_page):
    page = add_remove_page.open().add(3)
    assert page.count() == 3
    page.delete_last()
    assert page.count() == 2
