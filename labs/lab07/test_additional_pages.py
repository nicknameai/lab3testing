import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


ALLOWED_NOTIFICATIONS = {
    "Action successful",
    "Action unsuccesful, please try again",
}


def test_upload_generated_file(driver, wait, base_url, upload_path):
    upload_path.write_text("Учебный файл для загрузки.\n", encoding="utf-8")
    driver.get(f"{base_url}/upload")
    driver.find_element(By.ID, "file-upload").send_keys(str(upload_path))
    driver.find_element(By.ID, "file-submit").click()
    # Успешная загрузка подтверждается заголовком и именем файла.
    heading = wait.until(EC.visibility_of_element_located((By.TAG_NAME, "h3")))
    assert heading.text == "File Uploaded!"
    uploaded_name = driver.find_element(By.ID, "uploaded-files").text
    assert uploaded_name == upload_path.name


@pytest.mark.parametrize("_attempt", [1, 2], ids=["first-run", "second-run"])
def test_random_notification_is_allowed(driver, wait, base_url, _attempt):
    driver.get(f"{base_url}/notification_message")
    # После редиректа ждём сообщения из flash-сессии.
    flash = wait.until(EC.visibility_of_element_located((By.ID, "flash")))
    message = " ".join(flash.text.replace("×", "").split())
    assert message in ALLOWED_NOTIFICATIONS
    assert driver.find_element(By.CSS_SELECTOR, ".example h3").text == (
        "Notification Message"
    )


def test_download_file(
    driver, wait, base_url, download_dir, download_filename
):
    driver.get(f"{base_url}/download")
    driver.find_element(By.LINK_TEXT, download_filename).click()
    destination = download_dir / download_filename
    # Ждём файл с конечным именем и исчезновение временных файлов браузера.
    wait.until(lambda browser: (
        destination.is_file()
        and not any(path.suffix in {".crdownload", ".part", ".tmp"}
                    for path in download_dir.iterdir())
    ))
    assert destination.is_file()
    assert destination.stat().st_size > 0
