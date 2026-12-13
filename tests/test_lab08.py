from decimal import Decimal

import pytest
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By


def values(driver, column):
    return [
        cell.text
        for cell in driver.find_elements(By.CSS_SELECTOR, f"#table2 tbody .{column}")
    ]


def test_rows(driver, base_url):
    driver.get(base_url + "/tables")
    names = values(driver, "last-name")
    assert len(names) == 4
    assert names[0] == "Smith"


def test_total(driver, base_url):
    driver.get(base_url + "/tables")
    assert sum(Decimal(v.removeprefix("$")) for v in values(driver, "dues")) == Decimal(
        "251.00"
    )


def test_sort(driver, base_url, wait):
    driver.get(base_url + "/tables")
    before = values(driver, "last-name")
    assert before != sorted(before)
    driver.find_element(By.CSS_SELECTOR, "#table2 thead .last-name").click()
    wait.until(lambda d: values(d, "last-name") == sorted(before))


def test_content(driver, base_url):
    driver.get(base_url + "/dynamic_content")
    for _ in range(2):
        rows = driver.find_elements(By.CSS_SELECTOR, "#content .large-10 > .row")
        assert len(rows) == 3
        for row in rows:
            assert row.find_element(By.TAG_NAME, "img").get_attribute("src")
            assert row.text.strip()
        driver.refresh()


def test_images(driver, base_url, wait):
    driver.get(base_url + "/broken_images")
    images = driver.find_elements(By.CSS_SELECTOR, ".example img")
    wait.until(lambda _: all(img.get_property("complete") for img in images))
    assert [img.get_property("naturalWidth") > 0 for img in images] == [
        False,
        False,
        True,
    ]


def test_scroll(driver, base_url, wait):
    driver.get(base_url + "/infinite_scroll")

    def count(d):
        return len(d.find_elements(By.CLASS_NAME, "jscroll-added"))

    wait.until(
        lambda d: d.execute_script(
            "return document.documentElement.scrollHeight > innerHeight && jQuery.active === 0"
        )
    )
    initial = count(driver)
    driver.execute_script("window.scrollTo(0, document.documentElement.scrollHeight)")
    wait.until(lambda d: count(d) > initial)


def test_stale(driver, base_url):
    driver.get(base_url + "/infinite_scroll")
    old = driver.find_element(By.CLASS_NAME, "scroll")
    driver.refresh()
    with pytest.raises(StaleElementReferenceException):
        old.is_displayed()
    assert driver.find_element(By.CLASS_NAME, "scroll").is_displayed()
