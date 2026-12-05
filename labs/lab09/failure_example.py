"""Ручная демонстрация скриншота; команда запуска находится в README."""

from selene import have


def test_intentional_failure(browser):
    browser.open("/login")
    # Намеренно неверное ожидание, обычный прогон этот файл не собирает.
    browser.element("h2").should(
        have.text("Намеренно отсутствующий заголовок")
    )
