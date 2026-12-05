import os
from pathlib import Path
from tempfile import TemporaryDirectory
from uuid import uuid4

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def download_dir(tmp_path):
    root = Path(os.getenv("DOWNLOAD_DIR", str(tmp_path))).expanduser()
    root = root.resolve()
    root.mkdir(parents=True, exist_ok=True)
    # Каждый тест начинает с пустого каталога; удаляется только его подкаталог.
    with TemporaryDirectory(prefix="lab07-", dir=root) as directory:
        yield Path(directory)


@pytest.fixture
def upload_path(tmp_path):
    # Путь можно изменить здесь; заранее существующий файл не нужен.
    return tmp_path / f"lab07-{uuid4().hex}.txt"


@pytest.fixture
def download_filename():
    filename = os.getenv("DOWNLOAD_FILE_NAME", "some-file.txt")
    if (not filename or filename in {".", ".."}
            or Path(filename).name != filename):
        raise ValueError("DOWNLOAD_FILE_NAME должен быть именем без каталога")
    return filename


@pytest.fixture
def entry_ad(driver, wait, base_url):
    driver.get(f"{base_url}/entry_ad")
    # Оверлей показывается отложенным обработчиком после загрузки документа.
    wait.until(EC.visibility_of_element_located((By.ID, "modal")))
    return driver
