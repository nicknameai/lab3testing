import base64
import re
from uuid import uuid4

import pytest
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.support.ui import WebDriverWait

from framework.browser import create_driver
from labs.lab10.config import Settings


@pytest.fixture(scope="session")
def settings():
    return Settings.from_env()


@pytest.fixture(scope="session")
def base_url(settings):
    return settings.base_url


@pytest.fixture
def download_dir():
    return None


@pytest.fixture
def driver(settings, download_dir):
    browser = create_driver(settings.browser_name, download_dir)
    try:
        browser.set_window_size(1280, 900)
        browser.implicitly_wait(0)
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def wait(driver, settings):
    return WebDriverWait(driver, settings.timeout)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if not report.failed or report.when not in {"setup", "call"}:
        return
    browser = item.funcargs.get("driver")
    if browser is None:
        # Selene сохраняет артефакты собственных ожиданий самостоятельно.
        return
    settings = item.funcargs.get("settings") or Settings.from_env()
    try:
        directory = settings.artifacts_dir / "selenium"
        directory.mkdir(parents=True, exist_ok=True)
        name = re.sub(r"[^a-zA-Z0-9_-]", "_", item.name)[:80]
        path = directory / f"{name}_{report.when}_{uuid4().hex}.png"
        screenshot = browser.get_screenshot_as_base64()
        path.write_bytes(base64.b64decode(screenshot))
        report.sections.append(("Скриншот", str(path)))
        if item.config.pluginmanager.hasplugin("html"):
            import pytest_html

            extras = getattr(report, "extras", [])
            extras.append(pytest_html.extras.png(screenshot, name="Скриншот"))
            report.extras = extras
    except (WebDriverException, OSError) as error:
        # Ошибка создания артефакта не должна заменять исходное падение теста.
        report.sections.append(("Не удалось сохранить скриншот", str(error)))
