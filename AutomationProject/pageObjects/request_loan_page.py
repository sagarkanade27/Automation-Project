from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pageObjects.Base_page import Base_page


class RequestLoanPage(Base_page):

    request_loan = (By.LINK_TEXT, "Request Loan")
    amount = (By.ID, "amount")
    down_payment = (By.ID, "downPayment")
    from_account = (By.ID, "fromAccountId")

    apply_now = (
        By.XPATH,
        "//input[@value='Apply Now']"
    )

    def __init__(self, driver):
        super().__init__(driver)

    def click_request_loan(self):
        self.click(self.request_loan)

    def enter_loan_details(self):
        self.enter_text(self.amount, "1000")
        self.enter_text(self.down_payment, "100")

    def select_from_account(self, account_number):
        Select(
            self.driver.find_element(*self.from_account)
        ).select_by_visible_text(account_number)

    def select_first_account(self):
        Select(
            self.driver.find_element(*self.from_account)
        ).select_by_index(0)

    def click_apply_now(self):
        self.click(self.apply_now)