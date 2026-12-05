import pytest

from labs.lab10.pages.entry_ad_page import EntryAdPage


@pytest.fixture
def entry_ad_page(driver, settings):
    return EntryAdPage(driver, settings.base_url, settings.timeout)
