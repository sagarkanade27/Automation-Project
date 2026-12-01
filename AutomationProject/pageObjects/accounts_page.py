from selenium.webdriver.common.by import By
from pageObjects.Base_page import Base_page


class AccountsPage(Base_page):

    accounts_overview = (By.LINK_TEXT, "Accounts Overview")

    account_number = (
        By.XPATH,
        "//*[@id='accountTable']/tbody/tr[1]/td[1]/a"
    )

    def __init__(self, driver):
        super().__init__(driver)

    def click_accounts_overview(self):
        self.click(self.accounts_overview)

    def get_account_number(self):
        return self.driver.find_element(*self.account_number).text.strip()

    def click_account(self, account_number):
        self.driver.find_element(
            By.LINK_TEXT, account_number
        ).click()