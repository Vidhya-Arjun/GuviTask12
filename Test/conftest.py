import pytest
from selenium import webdriver

@pytest.fixture(scope="function")

def set_up():
    driver = webdriver.Chrome()
    driver.get("https://www.guvi.in/")
    driver.maximize_window()
    driver.implicitly_wait(5)
    yield driver
    driver.quit()