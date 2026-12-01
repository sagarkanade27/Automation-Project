import time

import pytest

from pageObjects.accounts_page import AccountsPage
from pageObjects.bill_pay_page import BillPayPage
from Utilities.logger import LogGen

logger = LogGen.loggen()

@pytest.mark.order(7)
def test_bill_pay(setup):

    driver = setup

    ap = AccountsPage(driver)
    bp = BillPayPage(driver)

    ap.click_accounts_overview()

    time.sleep(2)

    account_number = ap.get_account_number()

    print("Captured source account number:", account_number)

    bp.click_bill_pay()

    time.sleep(2)

    bp.enter_payee_details()

    bp.select_from_account(account_number)

    bp.click_send_payment()

    time.sleep(2)

    driver.save_screenshot("Screenshots/bill_pay_screenshot.png")

    logger.info("Bill payment submitted")