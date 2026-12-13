from selenium.webdriver.common.by import By


class LoginPage:
    USER = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    SUBMIT = (By.CSS_SELECTOR, "#login button")
    FLASH = (By.ID, "flash")
    LOGOUT = (By.CSS_SELECTOR, "a[href='/logout']")

    def __init__(self, driver):
        self.driver = driver

    def open(self, url):
        self.driver.get(url + "/login")
        return self

    def submit(self, user="", password=""):
        self.driver.find_element(*self.USER).send_keys(user)
        self.driver.find_element(*self.PASSWORD).send_keys(password)
        self.driver.find_element(*self.SUBMIT).click()
        return self

    def logout(self):
        self.driver.find_element(*self.LOGOUT).click()
        return self

    @property
    def message(self):
        return self.driver.find_element(*self.FLASH).text.strip(" ×\n")


class AddRemovePage:
    ADD = (By.CSS_SELECTOR, ".example > button")
    ITEMS = (By.CSS_SELECTOR, "#elements button")

    def __init__(self, driver):
        self.driver = driver

    def open(self, url):
        self.driver.get(url + "/add_remove_elements/")
        return self

    def add(self, count):
        for _ in range(count):
            self.driver.find_element(*self.ADD).click()
        return self

    def remove_last(self):
        self.driver.find_elements(*self.ITEMS)[-1].click()
        return self

    @property
    def count(self):
        return len(self.driver.find_elements(*self.ITEMS))
