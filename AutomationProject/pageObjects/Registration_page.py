from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from pageObjects.Base_page import Base_page

class RegistrationPage(Base_page):

    first_name = (By.ID, 'customer.firstName')
    last_name = (By.ID, 'customer.lastName')
    Address = (By.ID, 'customer.address.street')
    city_name = (By.ID, 'customer.address.city')
    state_name = (By.ID, 'customer.address.state')
    zip_code = (By.ID, 'customer.address.zipCode')
    phone_number = (By.ID, 'customer.phoneNumber')
    ssn_number = (By.ID, 'customer.ssn')
    username = (By.ID, 'customer.username')
    password = (By.ID, 'customer.password')
    confirm_password = (By.ID, 'repeatedPassword')
    button= (By.XPATH,"//input[@value='Register']")

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def registration(self, fname, lname, address, city, state, zipcode, phone, ssn, uname, pwd,cpwd):
        self.enter_text(self.first_name, fname)
        self.enter_text(self.last_name, lname)
        self.enter_text(self.Address, address)
        self.enter_text(self.city_name, city)
        self.enter_text(self.state_name, state)
        self.enter_text(self.zip_code, zipcode)
        self.enter_text(self.phone_number, phone)
        self.enter_text(self.ssn_number, ssn)
        self.enter_text(self.username, uname)
        self.enter_text(self.password, pwd)
        self.enter_text(self.confirm_password, cpwd)

    def click_register(self):
        self.click(self.button)











