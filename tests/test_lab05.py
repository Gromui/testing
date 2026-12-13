import pytest
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec

from pages.variant import VariantPages


@pytest.mark.parametrize(
    "kind,accept,result",
    [
        ("Alert", True, "You successfully clicked an alert"),
        ("Confirm", True, "You clicked: Ok"),
        ("Confirm", False, "You clicked: Cancel"),
        ("Prompt", True, "You entered: hello"),
        ("Prompt", False, "You entered: null"),
    ],
)
def test_dialog(driver, wait, base_url, kind, accept, result):
    page = VariantPages(driver, base_url)
    dialog = page.dialog(wait, kind)
    text = dialog.text
    if kind == "Prompt" and accept:
        dialog.send_keys("hello")
    dialog.accept() if accept else dialog.dismiss()
    assert text == "I am a JS " + ("prompt" if kind == "Prompt" else kind)
    assert page.result() == result


def test_editor(driver, wait, base_url):
    driver.get(base_url + "/iframe")
    wait.until(ec.frame_to_be_available_and_switch_to_it((By.CSS_SELECTOR, "iframe")))
    try:
        body = wait.until(ec.element_to_be_clickable((By.ID, "tinymce")))
        body.click()
        body.send_keys(Keys.CONTROL, "a", Keys.NULL)
        body.send_keys("variant 9")
        assert body.text == "variant 9"
    finally:
        driver.switch_to.default_content()
    assert "TinyMCE" in driver.find_element(By.TAG_NAME, "h3").text


def test_nested_return(driver, wait, base_url):
    driver.get(base_url + "/nested_frames")
    try:
        for name in ("frame-top", "frame-middle"):
            wait.until(ec.frame_to_be_available_and_switch_to_it(name))
        assert driver.find_element(By.ID, "content").text == "MIDDLE"
    finally:
        driver.switch_to.default_content()
    assert driver.find_element(By.NAME, "frame-bottom").tag_name == "frame"


def test_window_return(driver, wait, base_url):
    driver.get(base_url + "/windows")
    parent = driver.current_window_handle
    driver.find_element(By.LINK_TEXT, "Click Here").click()
    wait.until(ec.number_of_windows_to_be(2))
    (child,) = set(driver.window_handles) - {parent}
    driver.switch_to.window(child)
    try:
        assert wait.until(ec.title_is("New Window"))
    finally:
        driver.close()
        driver.switch_to.window(parent)
    assert driver.current_window_handle == parent
    assert driver.title == "The Internet"
