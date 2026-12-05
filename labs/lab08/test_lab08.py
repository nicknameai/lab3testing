import pytest
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def test_image_page_structure(broken_images):
    heading = broken_images.find_element(By.TAG_NAME, "h3").text
    assert heading == "Broken Images"
    sources = [
        image.get_dom_attribute("src") for image in
        broken_images.find_elements(By.CSS_SELECTOR, ".example img")
    ]
    assert sources == ["asdf.jpg", "hjkl.jpg", "img/avatar-blank.jpg"]


@pytest.mark.parametrize(
    "source,expected_loaded",
    [("asdf.jpg", False), ("hjkl.jpg", False), ("img/avatar-blank.jpg", True)],
    ids=["first-broken", "second-broken", "valid-avatar"],
)
def test_image_loading_state(broken_images, source, expected_loaded):
    image = broken_images.find_element(
        By.CSS_SELECTOR, f".example img[src='{source}']"
    )
    state = broken_images.execute_script("""
        const image = arguments[0];
        return {complete: image.complete, width: image.naturalWidth};
    """, image)
    assert state["complete"]
    assert (state["width"] > 0) == expected_loaded


def test_image_structure_survives_refresh(broken_images, wait):
    sources_before = [
        image.get_dom_attribute("src") for image in
        broken_images.find_elements(By.CSS_SELECTOR, ".example img")
    ]
    broken_images.refresh()
    wait.until(EC.visibility_of_element_located(
        (By.CSS_SELECTOR, ".example h3")
    ))
    sources_after = [
        image.get_dom_attribute("src") for image in
        broken_images.find_elements(By.CSS_SELECTOR, ".example img")
    ]
    assert sources_after == sources_before
    assert len(sources_after) == 3


def test_stale_element_and_correct_new_lookup(broken_images, wait):
    # Только учебный тест намеренно сохраняет WebElement через refresh.
    old_heading = broken_images.find_element(By.CSS_SELECTOR, ".example h3")
    broken_images.refresh()
    wait.until(EC.staleness_of(old_heading))
    with pytest.raises(StaleElementReferenceException):
        _ = old_heading.text
    heading = wait.until(EC.visibility_of_element_located(
        (By.CSS_SELECTOR, ".example h3")
    ))
    assert heading.text == "Broken Images"
