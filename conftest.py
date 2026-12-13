import os
from pathlib import Path
from tempfile import TemporaryDirectory

import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait

BROWSER = os.getenv("BROWSER", "chrome")
TIMEOUT = float(os.getenv("TIMEOUT", "10"))
UPLOAD = "sample.txt"
DOWNLOAD_ROOT = Path(os.getenv("DOWNLOAD_ROOT", "artifacts/downloads")).resolve()


@pytest.fixture(scope="session")
def base_url():
    return os.getenv("BASE_URL", "https://the-internet.herokuapp.com").rstrip("/")


@pytest.fixture
def upload(tmp_path):
    return tmp_path / UPLOAD


@pytest.fixture
def downloads():
    DOWNLOAD_ROOT.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=DOWNLOAD_ROOT) as folder:
        yield Path(folder)


@pytest.fixture
def driver(downloads):
    if BROWSER == "chrome":
        options = webdriver.ChromeOptions()
        options.add_experimental_option("prefs", {
            "download.default_directory": str(downloads),
            "download.prompt_for_download": False,
        })
        factory = webdriver.Chrome
    elif BROWSER == "firefox":
        options = webdriver.FirefoxOptions()
        options.set_preference("browser.download.folderList", 2)
        options.set_preference("browser.download.dir", str(downloads))
        options.set_preference("browser.helperApps.neverAsk.saveToDisk", "text/plain,application/octet-stream")
        factory = webdriver.Firefox
    else:
        raise ValueError(f"Unknown browser: {BROWSER}")
    if os.getenv("HEADLESS", "1") == "1":
        options.add_argument("--headless")
    options.page_load_strategy = "eager"
    with factory(options=options) as session:
        session.set_window_size(1280, 900)
        yield session


@pytest.fixture
def wait(driver):
    return WebDriverWait(driver, TIMEOUT)

