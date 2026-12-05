import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.parametrize(
    "frames,text",
    [(("frame-top", "frame-left"), "LEFT"),
     (("frame-top", "frame-middle"), "MIDDLE"),
     (("frame-top", "frame-right"), "RIGHT"),
     (("frame-bottom",), "BOTTOM")],
    ids=["left", "middle", "right", "bottom"],
)
def test_read_nested_frame(driver, wait, base_url, frames, text):
    driver.get(f"{base_url}/nested_frames")
    try:
        for name in frames:
            # Ждём доступности фрейма и переключаемся по имени.
            wait.until(EC.frame_to_be_available_and_switch_to_it(name))
        assert driver.find_element(By.TAG_NAME, "body").text.strip() == text
    finally:
        driver.switch_to.default_content()


def test_switch_between_sibling_frames(driver, wait, base_url):
    driver.get(f"{base_url}/nested_frames")
    try:
        wait.until(EC.frame_to_be_available_and_switch_to_it("frame-top"))
        wait.until(EC.frame_to_be_available_and_switch_to_it("frame-left"))
        assert driver.find_element(By.TAG_NAME, "body").text.strip() == "LEFT"
        driver.switch_to.parent_frame()
        wait.until(EC.frame_to_be_available_and_switch_to_it("frame-right"))
        assert driver.find_element(By.TAG_NAME, "body").text.strip() == "RIGHT"
    finally:
        driver.switch_to.default_content()


def test_return_to_root_and_open_bottom_frame(driver, wait, base_url):
    driver.get(f"{base_url}/nested_frames")
    try:
        wait.until(EC.frame_to_be_available_and_switch_to_it("frame-top"))
        wait.until(EC.frame_to_be_available_and_switch_to_it("frame-middle"))
        assert driver.find_element(By.ID, "content").text == "MIDDLE"
        driver.switch_to.default_content()
        names = [frame.get_attribute("name")
                 for frame in driver.find_elements(By.TAG_NAME, "frame")]
        assert names == ["frame-top", "frame-bottom"]
        wait.until(EC.frame_to_be_available_and_switch_to_it("frame-bottom"))
        text = driver.find_element(By.TAG_NAME, "body").text.strip()
        assert text == "BOTTOM"
    finally:
        driver.switch_to.default_content()
