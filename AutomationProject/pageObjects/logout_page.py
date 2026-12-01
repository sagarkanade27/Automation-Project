from selenium.webdriver.common.by import By
from pageObjects.Base_page import Base_page


class LogoutPage(Base_page):

    logout = (By.LINK_TEXT, "Log Out")

    def __init__(self, driver):
        super().__init__(driver)

    def click_logout(self):
        self.click(self.logout)