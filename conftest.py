import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import os
import time

# ChromeDriver
CHROMEDRIVER_PATH = r"C:\Users\elimj\Downloads\chromedriver-win64\chromedriver.exe"

@pytest.fixture
def driver():
    service = Service(CHROMEDRIVER_PATH)
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    yield driver
    driver.quit()

# Capturar pantalla cuando falle la prueba
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver")
        if driver:
            screenshot_dir = "capturas de pantalla"
            os.makedirs(screenshot_dir, exist_ok=True)
            filename = f"{item.name}_{int(time.time())}.png"
            driver.save_screenshot(os.path.join(screenshot_dir, filename))

# Creacion de documento HTML
def pytest_configure(config):
    reporte_dir = "reportes"
    os.makedirs(reporte_dir, exist_ok=True)
    if not config.option.htmlpath:
        config.option.htmlpath = os.path.join(reporte_dir, "reporte.html")
