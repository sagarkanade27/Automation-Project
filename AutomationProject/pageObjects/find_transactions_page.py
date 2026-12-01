from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pageObjects.Base_page import Base_page


class FindTransactionsPage(Base_page):

    find_transactions = (By.LINK_TEXT, "Find Transactions")
    account_id = (By.ID, "accountId")
    amount = (By.ID, "amount")
    find_by_amount = (By.ID, "findByAmount")

    def __init__(self, driver):
        super().__init__(driver)

    def click_find_transactions(self):
        self.click(self.find_transactions)

    def select_account(self, account_number):
        Select(
            self.driver.find_element(*self.account_id)
        ).select_by_visible_text(account_number)

    def enter_amount(self):
        self.enter_text(self.amount, "100")

    def click_find_by_amount(self):
        self.click(self.find_by_amount)