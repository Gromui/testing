import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec

FINISH = (By.CSS_SELECTOR, "#finish h4")
FIELD = (By.CSS_SELECTOR, "#input-example input")
BOX = (By.CSS_SELECTOR, "#checkbox-example input")


@pytest.mark.parametrize("example", [1, 2])
def test_loading(driver, base_url, wait, example):
    driver.get(f"{base_url}/dynamic_loading/{example}")
    driver.find_element(By.CSS_SELECTOR, "#start button").click()
    # Ждём появления индикатора загрузки.
    wait.until(ec.visibility_of_element_located((By.ID, "loading")))
    assert "Hello World!" not in driver.find_element(By.ID, "content").text
    # Ждём видимый заголовок, включая случай отложенного создания DOM.
    assert wait.until(ec.visibility_of_element_located(FINISH)).text == "Hello World!"


def test_restore_checkbox(driver, base_url, wait):
    driver.get(base_url + "/dynamic_controls")
    toggle = driver.find_element(By.CSS_SELECTOR, "#checkbox-example button")
    toggle.click()
    # Ждём удаления исходного флажка.
    wait.until(ec.invisibility_of_element_located(BOX))
    toggle.click()
    # Ждём новый активный флажок.
    box = wait.until(ec.element_to_be_clickable(BOX))
    box.click()
    assert box.is_selected()


def enable(driver, base_url, wait):
    driver.get(base_url + "/dynamic_controls")
    driver.find_element(By.CSS_SELECTOR, "#input-example button").click()
    # Ждём доступное для ввода поле.
    return wait.until(ec.element_to_be_clickable(FIELD))


def test_type(driver, base_url, wait):
    field = enable(driver, base_url, wait)
    field.send_keys("lab")
    assert field.get_property("value") == "lab"


def test_disable(driver, base_url, wait):
    field = enable(driver, base_url, wait)
    driver.find_element(By.CSS_SELECTOR, "#input-example button").click()
    # Ждём блокировки поля после Disable.
    wait.until_not(ec.element_to_be_clickable(FIELD))
    assert not field.is_enabled()
