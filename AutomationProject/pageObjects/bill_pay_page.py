from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pageObjects.Base_page import Base_page


class BillPayPage(Base_page):

    bill_pay = (By.LINK_TEXT, "Bill Pay")

    payee_name = (By.NAME, "payee.name")
    street = (By.NAME, "payee.address.street")
    city = (By.NAME, "payee.address.city")
    state = (By.NAME, "payee.address.state")
    zipcode = (By.NAME, "payee.address.zipCode")
    phone = (By.NAME, "payee.phoneNumber")
    account_number = (By.NAME, "payee.accountNumber")
    verify_account = (By.NAME, "verifyAccount")
    amount = (By.NAME, "amount")
    from_account = (By.NAME, "fromAccountId")

    send_payment = (
        By.XPATH,
        "//input[@value='Send Payment']"
    )

    def __init__(self, driver):
        super().__init__(driver)

    def click_bill_pay(self):
        self.click(self.bill_pay)

    def enter_payee_details(self):
        self.enter_text(self.payee_name, "Test Payee")
        self.enter_text(self.street, "Main Street")
        self.enter_text(self.city, "Belagavi")
        self.enter_text(self.state, "Karnataka")
        self.enter_text(self.zipcode, "590001")
        self.enter_text(self.phone, "9876543210")
        self.enter_text(self.account_number, "49308")
        self.enter_text(self.verify_account, "49308")
        self.enter_text(self.amount, "50")

    def select_from_account(self, account_number):
        Select(
            self.driver.find_element(*self.from_account)
        ).select_by_visible_text(account_number)

    def click_send_payment(self):
        self.click(self.send_payment)