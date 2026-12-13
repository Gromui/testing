import pytest
from selenium.webdriver.common.by import By

from pages.forms import LoginPage

VALID = "SuperSecretPassword!"
NO_USER = "Your username is invalid!"
BAD_PASSWORD = "Your password is invalid!"
LOGINS = [
    ("tomsmith", VALID, "You logged into a secure area!"),
    ("tomsmith", "bad", BAD_PASSWORD),
    ("unknown", VALID, NO_USER),
    ("", VALID, NO_USER),
    ("tomsmith", "", BAD_PASSWORD),
]
BOXES = [(0, False, "Checkboxes"), (1, True, "Checkboxes")]
CODES = [
    (code, f"This page returned a {code} status code.") for code in (200, 404, 500)
]


@pytest.mark.parametrize(
    "user,password,expected",
    LOGINS,
    ids=["valid", "bad-password", "unknown", "empty-user", "empty-password"],
)
def test_login(driver, base_url, wait, user, password, expected):
    assert (
        LoginPage(driver, wait).open(base_url).submit(user, password).message
        == expected
    )


@pytest.mark.parametrize("index,selected,title", BOXES, ids=["unchecked", "checked"])
def test_box(driver, base_url, index, selected, title):
    driver.get(base_url + "/checkboxes")
    assert driver.find_element(By.TAG_NAME, "h3").text == title
    assert (
        driver.find_elements(By.CSS_SELECTOR, "#checkboxes input")[index].is_selected()
        == selected
    )


@pytest.mark.parametrize(
    "code,expected", CODES, ids=["ok-200", "missing-404", "error-500"]
)
def test_status(driver, base_url, code, expected):
    driver.get(base_url + "/status_codes")
    driver.find_element(By.LINK_TEXT, str(code)).click()
    assert expected in driver.find_element(By.CSS_SELECTOR, ".example p").text
