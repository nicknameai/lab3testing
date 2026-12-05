from pathlib import Path

from selenium import webdriver


def create_driver(browser_name, download_dir=None):
    browsers = {
        "chrome": webdriver.Chrome,
        "firefox": webdriver.Firefox,
        "edge": webdriver.Edge,
    }
    options_types = {
        "chrome": webdriver.ChromeOptions,
        "firefox": webdriver.FirefoxOptions,
        "edge": webdriver.EdgeOptions,
    }
    options = options_types[browser_name]()
    if download_dir is not None:
        directory = str(Path(download_dir).resolve())
        if browser_name == "firefox":
            options.set_preference("browser.download.folderList", 2)
            options.set_preference("browser.download.dir", directory)
            options.set_preference("browser.download.useDownloadDir", True)
            options.set_preference(
                "browser.helperApps.neverAsk.saveToDisk",
                "text/plain,application/octet-stream,text/csv,"
                "application/pdf,application/zip,image/png,image/jpeg",
            )
            options.set_preference("pdfjs.disabled", True)
        else:
            options.add_experimental_option("prefs", {
                "download.default_directory": directory,
                "download.prompt_for_download": False,
                "download.directory_upgrade": True,
            })
    return browsers[browser_name](options=options)
