def test_overlay_returns_after_clearing_state(entry_ad_page):
    page = entry_ad_page.open().wait_for_overlay()
    assert page.is_visible()
    assert page.title().lower() == "this is a modal window"

    page.close()
    assert not page.is_visible()
    page.refresh()
    assert page.stays_hidden(), "Закрытый оверлей появился после обновления"

    page.clear_state().open().wait_for_overlay()
    assert page.is_visible()
    assert page.title().lower() == "this is a modal window"
