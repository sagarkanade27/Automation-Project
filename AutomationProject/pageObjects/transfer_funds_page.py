from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pageObjects.Base_page import Base_page


class TransferFundsPage(Base_page):

    transfer_funds = (By.LINK_TEXT, "Transfer Funds")
    amount = (By.ID, "amount")
    from_account = (By.ID, "fromAccountId")
    to_account = (By.ID, "toAccountId")

    transfer_button = (
        By.XPATH,
        "//*[@id='transferForm']/div[2]/input"
    )

    def __init__(self, driver):
        super().__init__(driver)

    def click_transfer_funds(self):
        self.click(self.transfer_funds)

    def enter_amount(self):
        self.enter_text(self.amount, "100")

    def select_from_account(self, account_number):
        Select(
            self.driver.find_element(*self.from_account)
        ).select_by_visible_text(account_number)

    def select_to_account(self):
        Select(
            self.driver.find_element(*self.to_account)
        ).select_by_index(1)

    def click_transfer(self):
        self.click(self.transfer_button)