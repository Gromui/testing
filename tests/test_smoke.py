def test_home(driver, base_url):
    driver.get(base_url)
    assert driver.title == "The Internet"
