import pytest
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import Select

from pages.variant import VariantPages


def test_drag(driver, base_url):
    assert VariantPages(driver, base_url).swap() == ["B", "A"]


@pytest.mark.parametrize("value", ["1", "2"])
def test_choice(driver, base_url, value):
    driver.get(base_url + "/dropdown")
    dropdown = Select(driver.find_element(By.ID, "dropdown"))
    dropdown.select_by_value(value)
    assert dropdown.first_selected_option.text == f"Option {value}"


def test_hover(driver, base_url, wait):
    driver.get(base_url + "/hovers")
    figures = driver.find_elements(By.CLASS_NAME, "figure")
    assert len(figures) == 3
    for i, figure in enumerate(figures, 1):
        ActionChains(driver).move_to_element(figure).perform()
        assert (
            wait.until(ec.visibility_of(figure.find_element(By.TAG_NAME, "h5"))).text
            == f"name: user{i}"
        )


def test_keys(driver, base_url, wait):
    driver.get(base_url + "/key_presses")
    for name in ["ENTER", "SPACE", "UP", "DOWN", "ESCAPE", "TAB"]:
        ActionChains(driver).send_keys(getattr(Keys, name)).perform()
        wait.until(
            ec.text_to_be_present_in_element((By.ID, "result"), "You entered: " + name)
        )


@pytest.mark.parametrize("value,expected", [("123", "123"), ("abc", "")])
def test_number(driver, base_url, value, expected):
    driver.get(base_url + "/inputs")
    field = driver.find_element(By.CSS_SELECTOR, "input[type=number]")
    field.send_keys(value)
    assert field.get_property("value") == expected


def test_slider(driver, base_url):
    driver.get(base_url + "/horizontal_slider")
    driver.find_element(By.TAG_NAME, "input").send_keys(Keys.HOME, Keys.RIGHT * 5)
    assert driver.find_element(By.ID, "range").text == "2.5"
