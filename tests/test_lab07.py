import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec

from pages.variant import MESSAGES, VariantPages


@pytest.mark.parametrize("attempt", [1, 2])
def test_notification(driver, base_url, attempt):
    message = VariantPages(driver, base_url).notify()
    print(message)
    assert message in MESSAGES, (attempt, message)


def test_upload(driver, base_url, upload, wait):
    upload.write_text("variant 9", encoding="utf-8")
    driver.get(base_url + "/upload")
    driver.find_element(By.ID, "file-upload").send_keys(str(upload))
    driver.find_element(By.ID, "file-submit").click()
    assert (
        wait.until(ec.visibility_of_element_located((By.ID, "uploaded-files"))).text
        == upload.name
    )
    assert driver.find_element(By.TAG_NAME, "h3").text == "File Uploaded!"


def test_download(driver, base_url, downloads, wait):
    driver.get(base_url + "/download")
    link = driver.find_element(By.CSS_SELECTOR, 'a[href$=".txt"]')
    target = downloads / link.text
    assert target.parent == downloads
    link.click()
    wait.until(lambda _: target.is_file())
    assert target.exists()


def test_ad(driver, base_url, wait):
    driver.get(base_url + "/entry_ad")
    modal = (By.ID, "modal")
    wait.until(ec.visibility_of_element_located(modal))
    driver.find_element(By.CSS_SELECTOR, ".modal-footer").click()
    wait.until(ec.invisibility_of_element_located(modal))
    wait.until(lambda d: d.execute_script("return jQuery.active === 0"))
    driver.refresh()
    # Стенд показывает рекламу с задержкой 500 мс.
    wait.until(lambda d: d.execute_script("return performance.now() > 1500"))
    assert ec.invisibility_of_element_located(modal)(driver)
