from selenium.webdriver.common.by import By
from time import sleep
from pages.base_page import Page

class LoginPage(Page):
    EMAIL = (By.CSS_SELECTOR, '[wized="emailInput"]')
    PASSWORD = (By. CSS_SELECTOR, '[wized="passwordInput"]')
    CONTINUE_BUTTON = (By.CSS_SELECTOR, '[wized="loginButton"]')


    def enter_email(self):
        self.input_text('TessaMcFee1@yahoo.com', *self.EMAIL)


    def enter_password(self):
        self.input_text("moneytesT1!",*self.PASSWORD)
        self.click(*self.CONTINUE_BUTTON)

