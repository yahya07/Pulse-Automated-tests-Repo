import pytest
from selenium import webdriver
from utils.config_reader import ConfigReader


@pytest.fixture
def driver():
    config = ConfigReader()
    browser = config.get("browser", "chrome")
    
    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "firefox":
        driver = webdriver.Firefox()
    else:
        driver = webdriver.Chrome()
    
    driver.maximize_window()
    yield driver
    driver.quit()
