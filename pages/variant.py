from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec

MESSAGES = {"Action successful", "Action unsuccesful, please try again"}


class VariantPages:
    def __init__(self, driver, base_url):
        self.driver = driver
        self.url = base_url

    def dialog(self, wait, kind):
        self.driver.get(self.url + "/javascript_alerts")
        self.driver.find_element(
            By.CSS_SELECTOR, f'button[onclick="js{kind}()"]'
        ).click()
        return wait.until(ec.alert_is_present())

    def result(self):
        return self.driver.find_element(By.ID, "result").text

    def swap(self):
        self.driver.get(self.url + "/drag_and_drop")
        a, b = self.driver.find_elements(By.CLASS_NAME, "column")
        ActionChains(self.driver).drag_and_drop(a, b).perform()
        return [col.text for col in self.driver.find_elements(By.CLASS_NAME, "column")]

    def notify(self):
        self.driver.get(self.url + "/notification_message")
        return self.driver.find_element(By.ID, "flash").text.strip(" ×\n")
