from pages.variant import MESSAGES, VariantPages


def test_variant_nine(driver, base_url, wait):
    pages = VariantPages(driver, base_url)
    dialog = pages.dialog(wait, "Alert")
    text = dialog.text
    dialog.accept()
    assert text == "I am a JS Alert"
    assert pages.result() == "You successfully clicked an alert"
    assert pages.swap() == ["B", "A"]
    assert pages.notify() in MESSAGES
