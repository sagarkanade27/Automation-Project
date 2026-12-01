from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pageObjects.Base_page import Base_page


class OpenNewAccountPage(Base_page):

    open_account = (By.LINK_TEXT, "Open New Account")
    account_type = (By.ID, "type")
    from_account = (By.ID, "fromAccountId")
    submit_button = (
        By.XPATH,
        "//input[@value='Open New Account']"
    )
    new_account_number = (By.ID, "newAccountId")

    def __init__(self, driver):
        super().__init__(driver)

    def click_open_new_account(self):
        self.click(self.open_account)

    def select_account_type(self):
        Select(
            self.driver.find_element(*self.account_type)
        ).select_by_visible_text("SAVINGS")

    def select_from_account(self, account_number):
        Select(
            self.driver.find_element(*self.from_account)
        ).select_by_visible_text(account_number)

    def click_open_account(self):
        self.click(self.submit_button)

    def get_new_account_number(self):
        return self.driver.find_element(
            *self.new_account_number
        ).text.strip()