import pytest
from selenium.common.exceptions import TimeoutException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def test_overlay_content_on_first_visit(entry_ad):
    title = entry_ad.find_element(By.CSS_SELECTOR, ".modal-title h3").text
    assert title.lower() == "this is a modal window"
    assert entry_ad.find_element(By.CSS_SELECTOR, ".modal-body").is_displayed()
    close_text = entry_ad.find_element(By.CSS_SELECTOR, ".modal-footer p").text
    assert close_text == "Close"


def test_close_overlay_with_close_button(entry_ad, wait):
    entry_ad.find_element(By.CSS_SELECTOR, ".modal-footer p").click()
    # Ждём скрытия модального окна.
    wait.until(EC.invisibility_of_element_located((By.ID, "modal")))
    assert not entry_ad.find_element(By.ID, "modal").is_displayed()
    assert entry_ad.find_element(By.ID, "restart-ad").is_displayed()


def test_click_inside_overlay_keeps_it_open(entry_ad):
    entry_ad.find_element(By.CSS_SELECTOR, ".modal-body p").click()
    assert entry_ad.find_element(By.ID, "modal").is_displayed()
    close = entry_ad.find_element(By.CSS_SELECTOR, ".modal-footer p")
    assert close.is_displayed()


def test_click_underlay_closes_overlay(entry_ad, wait, base_url):
    underlay = entry_ad.find_element(By.CSS_SELECTOR, "#modal .underlay")
    # Выбираем левый край фона на середине высоты, подальше от шапки.
    point = entry_ad.execute_script("""
        const underlay = arguments[0];
        const bounds = underlay.getBoundingClientRect();
        const x = Math.floor(bounds.left + 20);
        const y = Math.floor(bounds.top + bounds.height / 2);
        return {
            offsetX: 20 - Math.floor(bounds.width / 2),
            isUnderlay: document.elementFromPoint(x, y) === underlay
        };
    """, underlay)
    assert point["isUnderlay"], "Точка клика не принадлежит фону оверлея"
    # ActionChains считает смещение от центра элемента, а не от его угла.
    ActionChains(entry_ad).move_to_element_with_offset(
        underlay, point["offsetX"], 0
    ).click().perform()
    assert entry_ad.current_url == f"{base_url}/entry_ad"
    wait.until(EC.invisibility_of_element_located((By.ID, "modal")))
    assert not entry_ad.find_element(By.ID, "modal").is_displayed()


def test_closed_overlay_stays_hidden_after_refresh(entry_ad, wait):
    entry_ad.find_element(By.CSS_SELECTOR, ".modal-footer p").click()
    wait.until(EC.invisibility_of_element_located((By.ID, "modal")))
    # Закрытие отправляет POST: ждём завершения запроса до обновления страницы.
    wait.until(lambda driver: driver.execute_script(
        "return jQuery.active === 0"
    ))
    entry_ad.refresh()
    # Наблюдаем отсутствие весь таймаут, а не только до отложенного showAd.
    with pytest.raises(TimeoutException):
        wait.until(EC.visibility_of_element_located((By.ID, "modal")))
    assert not entry_ad.find_element(By.ID, "modal").is_displayed()
    heading = entry_ad.find_element(By.CSS_SELECTOR, ".example h3").text
    assert heading == "Entry Ad"
