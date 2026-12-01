import time

import pytest

from pageObjects.accounts_page import AccountsPage
from pageObjects.request_loan_page import RequestLoanPage
from Utilities.logger import LogGen

logger = LogGen.loggen()

@pytest.mark.order(10)
def test_request_loan(setup):

    driver = setup

    ap = AccountsPage(driver)
    lp = RequestLoanPage(driver)

    ap.click_accounts_overview()

    time.sleep(2)

    account_number = ap.get_account_number()

    print("Captured account number:", account_number)

    lp.click_request_loan()

    time.sleep(2)

    lp.enter_loan_details()

    lp.select_from_account(account_number)

    lp.click_apply_now()

    time.sleep(2)

    driver.save_screenshot("Screenshots/request_loan_screenshot.png")

    logger.info("Loan request submitted")