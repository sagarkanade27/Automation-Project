from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from pageObjects.Base_page import Base_page


class loginpage(Base_page):

    username = (By.XPATH, "//*[@id='loginPanel']/form/div[1]/input")
    password = (By.XPATH, "//*[@id='loginPanel']/form/div[2]/input")
    button = (By.XPATH, "//*[@id='loginPanel']/form/div[3]/input")

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def login(self, uname, pwd):
        self.enter_text(self.username, uname)
        self.enter_text(self.password, pwd)

    def click_login(self):
        self.click(self.button)
