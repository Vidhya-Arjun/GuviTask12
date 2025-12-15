import pytest
from selenium.common import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



class BasePage:
    def __init__(self, driver,timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, timeout)

    def set_locators(self,locators):
        try :
            self.wait.until(EC.presence_of_element_located(locators))
        except TimeoutException as ex:
            pytest.fail("Element not located")