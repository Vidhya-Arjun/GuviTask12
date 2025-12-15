from selenium.webdriver.common.by import By

from POM.BasePage import BasePage


class HomePage(BasePage):
    COURSES_XPATH = (By.XPATH,"//div[contains(@class,'basis-auto')]/a[@href='/courses/']/parent::*/*[1]")
    LIVE_CLASSES_XPATH = (By.XPATH,"//a[@href='#']/ancestor::div[contains(@class,'group relative')]/div[@id='liveclasses']")
    PRACTISE_XPATH = (By.XPATH,"//a[@href='/code-kata/']/ancestor::div[contains(@class,'invisible absolute')]/preceding-sibling::div")
    RESOURCES_XPATH = (By.XPATH,"//a[@href='/zen-class-review/']/parent::li/ancestor::div[contains(@class,cursor-pointer)]/div[@id='resources']")
    PRODUCTS_XPATH = (By.XPATH,"//a[@href='https://www.hackerkid.org/']/ancestor::div[contains(@class,'cursor-pointer')]//p[@id='solutionslink']")
    LOGIN_XPATH = (By.XPATH,"//a[@href='/sign-in/' and @id='login-btn']/parent::div[contains(@class,'items-center')]")
    SIGN_UP_XPATH =(By.XPATH,"//div[contains(@class,'rawbli-0')]/child::a[contains(text(),'Sign up') and @href='/register/']")

    def locate_course(self):
        self.set_locators(self.COURSES_XPATH)
    def locate_live_classes(self):
        self.set_locators(self.LIVE_CLASSES_XPATH)
    def locate_products(self):
        self.set_locators(self.PRACTISE_XPATH)
    def locate_resources(self):
        self.set_locators(self.RESOURCES_XPATH)
    def locate_login(self):
        self.set_locators(self.LOGIN_XPATH)
    def locate_sign_in(self):
        self.set_locators(self.SIGN_UP_XPATH)