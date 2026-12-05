import pytest
from selene import Browser, Config


@pytest.fixture(scope="session")
def selene_session(settings):
    # В Selene 2 имя браузера задаётся параметром driver_name.
    config = Config(
        base_url=settings.base_url,
        driver_name=settings.browser_name,
        timeout=settings.timeout,
        window_width=1280,
        window_height=900,
        reports_folder=str(settings.artifacts_dir / "selene"),
        save_screenshot_on_failure=True,
        save_page_source_on_failure=True,
    )
    browser = Browser(config)
    try:
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def browser(selene_session):
    # Общая сессия не должна переносить авторизацию и хранилища между тестами.
    selene_session.open("/")
    selene_session.driver.delete_all_cookies()
    selene_session.driver.execute_script(
        "localStorage.clear(); sessionStorage.clear();"
    )
    return selene_session
