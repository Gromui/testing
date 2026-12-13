import base64
import os
import re
from pathlib import Path
from tempfile import TemporaryDirectory

import pytest
import pytest_html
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


@pytest.fixture(scope="session")
def folder():
    DOWNLOAD_ROOT.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=DOWNLOAD_ROOT) as folder:
        yield Path(folder)


@pytest.fixture(scope="session")
def browser_session(folder):
    if BROWSER == "chrome":
        options = webdriver.ChromeOptions()
        if binary := os.getenv("CHROME_BINARY"):
            options.binary_location = binary
        options.add_argument("--window-size=1280,900")
        options.add_experimental_option(
            "prefs",
            {
                "download.default_directory": str(folder),
                "download.prompt_for_download": False,
            },
        )
        factory = webdriver.Chrome
    elif BROWSER == "firefox":
        options = webdriver.FirefoxOptions()
        options.set_preference("browser.download.folderList", 2)
        options.set_preference("browser.download.dir", str(folder))
        options.set_preference(
            "browser.helperApps.neverAsk.saveToDisk",
            "text/plain,application/octet-stream",
        )
        factory = webdriver.Firefox
    else:
        raise ValueError(f"Unknown browser: {BROWSER}")
    if os.getenv("HEADLESS", "1") == "1":
        options.add_argument("--headless")
    options.page_load_strategy = "normal"
    with factory(options=options) as session:
        session.set_window_size(1280, 900)
        yield session


@pytest.fixture
def wait(driver):
    return WebDriverWait(driver, TIMEOUT)


@pytest.fixture
def downloads(folder):
    for path in folder.iterdir():
        path.unlink()
    yield folder
    for path in folder.iterdir():
        path.unlink()


@pytest.fixture
def driver(browser_session, downloads):
    session = browser_session
    session.implicitly_wait(0)
    if session.current_url.startswith("http"):
        session.delete_all_cookies()
        session.execute_script("localStorage.clear(); sessionStorage.clear()")
    old = session.window_handles
    session.switch_to.new_window("tab")
    fresh = session.current_window_handle
    for handle in old:
        session.switch_to.window(handle)
        session.close()
    session.switch_to.window(fresh)
    yield session


@pytest.fixture(scope="session")
def selene_session(browser_session, base_url):
    from selene import Browser, Config

    return Browser(
        Config(
            driver=browser_session,
            base_url=base_url,
            driver_name=BROWSER,
            timeout=TIMEOUT,
            window_width=1280,
            window_height=900,
            reports_folder="artifacts/selene",
        )
    )


@pytest.fixture
def ui(driver, selene_session):
    return selene_session


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    result = yield
    report = result.get_result()
    session = item.funcargs.get("driver")
    if report.failed and session:
        from selenium.common.exceptions import WebDriverException

        try:
            png = session.get_screenshot_as_png()
        except WebDriverException:
            return
        folder = Path("artifacts/failures")
        folder.mkdir(parents=True, exist_ok=True)

        (folder / (re.sub(r"[^\w.-]", "_", item.nodeid) + ".png")).write_bytes(png)
        report.extras = [pytest_html.extras.png(base64.b64encode(png).decode())]
