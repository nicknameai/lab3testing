from decimal import Decimal

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def read_column(driver, column):
    values = [cell.text for cell in driver.find_elements(
        By.CSS_SELECTOR, f"#table2 tbody td.{column}"
    )]
    if column == "dues":
        return [Decimal(value.removeprefix("$")) for value in values]
    return values


def read_dynamic_structure(driver):
    # Возвращаем обычные данные, не сохраняя WebElement между обновлениями.
    return [
        (len(row.find_elements(By.TAG_NAME, "img")),
         bool(row.find_element(By.CSS_SELECTOR, ".large-10").text.strip()))
        for row in driver.find_elements(
            By.CSS_SELECTOR, ".example #content > .row"
        )
    ]


def test_table_row_count_and_specific_cell(driver, base_url):
    driver.get(f"{base_url}/tables")
    assert len(driver.find_elements(By.CSS_SELECTOR, "#table2 tbody tr")) == 4
    email = driver.find_element(
        By.CSS_SELECTOR, "#table2 tbody tr:first-child td.email"
    ).text
    assert email == "jsmith@gmail.com"


def test_due_column_sum_minimum_and_maximum(driver, base_url):
    driver.get(f"{base_url}/tables")
    dues = read_column(driver, "dues")
    assert len(dues) == 4
    assert sum(dues) == Decimal("251.00")
    assert min(dues) == Decimal("50.00")
    assert max(dues) == Decimal("100.00")


@pytest.mark.parametrize(
    "column", ["last-name", "dues"], ids=["last-name", "numeric-due"]
)
def test_sort_table_in_both_directions(driver, wait, base_url, column):
    driver.get(f"{base_url}/tables")
    original = read_column(driver, column)
    assert len(original) == 4
    header = (By.CSS_SELECTOR, f"#table2 thead .{column}")
    driver.find_element(*header).click()
    ascending = sorted(original)
    # Ждём фактической перестановки строк, затем читаем столбец заново.
    wait.until(lambda browser: read_column(browser, column) == ascending)
    assert read_column(driver, column) == ascending
    driver.find_element(*header).click()
    descending = sorted(original, reverse=True)
    wait.until(lambda browser: read_column(browser, column) == descending)
    assert read_column(driver, column) == descending


def test_dynamic_content_structure_after_refresh(driver, wait, base_url):
    driver.get(f"{base_url}/dynamic_content")
    locator = (By.CSS_SELECTOR, ".example #content > .row")
    # Текст и изображения случайны; проверяется структура трёх блоков.
    wait.until(EC.presence_of_all_elements_located(locator))
    before = read_dynamic_structure(driver)
    assert before == [(1, True)] * 3
    driver.refresh()
    wait.until(EC.presence_of_all_elements_located(locator))
    after = read_dynamic_structure(driver)
    assert after == before
    assert driver.find_element(By.CSS_SELECTOR, ".example h3").text == (
        "Dynamic Content"
    )


def test_infinite_scroll_loads_more_content(driver, wait, base_url):
    driver.get(f"{base_url}/infinite_scroll")
    added = (By.CSS_SELECTOR, ".jscroll-added")
    loading = (By.CSS_SELECTOR, ".jscroll-loading")
    # Первый блок загружается автоматически, пока ссылка находится в окне.
    wait.until(EC.presence_of_element_located(added))
    wait.until(EC.invisibility_of_element_located(loading))
    for _ in range(2):
        count_before = len(driver.find_elements(*added))
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
        # Ждём новый блок и завершение его AJAX-загрузки.
        wait.until(lambda browser: (
            len(browser.find_elements(*added)) > count_before
        ))
        wait.until(EC.invisibility_of_element_located(loading))
        assert len(driver.find_elements(*added)) > count_before
        assert driver.find_elements(*added)[-1].text.strip()
