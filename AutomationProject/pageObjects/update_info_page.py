from selenium.webdriver.common.by import By
from pageObjects.Base_page import Base_page


class UpdateInfoPage(Base_page):

    update_contact_info = (By.LINK_TEXT, "Update Contact Info")

    first_name = (By.ID, "customer.firstName")
    last_name = (By.ID, "customer.lastName")
    street = (By.ID, "customer.address.street")
    city = (By.ID, "customer.address.city")
    state = (By.ID, "customer.address.state")
    zipcode = (By.ID, "customer.address.zipCode")
    phone = (By.ID, "customer.phoneNumber")

    update_button = (
        By.XPATH,
        "//input[@value='Update Profile']"
    )

    def __init__(self, driver):
        super().__init__(driver)

    def click_update_contact_info(self):
        self.click(self.update_contact_info)

    def update_customer_details(self):
        self.driver.find_element(*self.first_name).clear()
        self.enter_text(self.first_name, "Sagar")

        self.driver.find_element(*self.last_name).clear()
        self.enter_text(self.last_name, "Kanade")

        self.driver.find_element(*self.street).clear()
        self.enter_text(self.street, "Main Street")

        self.driver.find_element(*self.city).clear()
        self.enter_text(self.city, "Belagavi")

        self.driver.find_element(*self.state).clear()
        self.enter_text(self.state, "Karnataka")

        self.driver.find_element(*self.zipcode).clear()
        self.enter_text(self.zipcode, "591217")

        self.driver.find_element(*self.phone).clear()
        self.enter_text(self.phone, "9876543210")

    def click_update_profile(self):
        self.click(self.update_button)