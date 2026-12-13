import pytest
from selenium.webdriver.common.by import By


@pytest.fixture(autouse=True)
def implicit(driver):
    driver.implicitly_wait(5)


def login(driver, base_url, password="SuperSecretPassword!", by=By.ID):
    driver.get(base_url + "/login")
    driver.find_element(by, "username").send_keys("tomsmith")
    driver.find_element(by, "password").send_keys(password)
    driver.find_element(By.CLASS_NAME, "radius").click()


def test_login(driver, base_url):
    login(driver, base_url)
    assert driver.find_element(By.CSS_SELECTOR, "a[href='/logout']").is_displayed()
    assert driver.current_url.endswith("/secure")


def test_wrong_password(driver, base_url):
    login(driver, base_url, "wrong", By.NAME)
    assert "Your password is invalid!" in driver.find_element(By.ID, "flash").text


def test_empty(driver, base_url):
    driver.get(base_url + "/login")
    driver.find_element(By.TAG_NAME, "button").click()
    assert (
        "Your username is invalid!" in driver.find_element(By.CLASS_NAME, "flash").text
    )


def test_logout(driver, base_url):
    login(driver, base_url)
    driver.find_element(By.LINK_TEXT, "Logout").click()
    assert driver.find_element(By.ID, "username").is_displayed()
    assert driver.current_url.endswith("/login")


@pytest.mark.parametrize("index", [0, 1])
def test_checkbox(driver, base_url, index):
    driver.get(base_url + "/checkboxes")
    box = driver.find_elements(By.CSS_SELECTOR, "#checkboxes input")[index]
    for state in (not box.is_selected(), box.is_selected()):
        box.click()
        assert box.is_selected() == state


def test_add(driver, base_url):
    driver.get(base_url + "/add_remove_elements/")
    # У кнопки добавления нет id, отличаем её от Delete по надписи.
    driver.find_element(By.XPATH, "//button[text()='Add Element']").click()
    assert driver.find_element(By.CLASS_NAME, "added-manually").text == "Delete"


def test_delete(driver, base_url):
    driver.get(base_url + "/add_remove_elements/")
    driver.find_element(By.TAG_NAME, "button").click()
    driver.find_element(By.CSS_SELECTOR, "#elements button").click()
    assert driver.find_element(By.ID, "elements").text == ""


def test_count(driver, base_url):
    driver.get(base_url + "/add_remove_elements/")
    add = driver.find_element(By.TAG_NAME, "button")
    for _ in range(3):
        add.click()
    assert len(driver.find_elements(By.CLASS_NAME, "added-manually")) == 3
