import time

import pytest

from pageObjects.accounts_page import AccountsPage
from pageObjects.find_transactions_page import FindTransactionsPage
from Utilities.logger import LogGen

logger = LogGen.loggen()

@pytest.mark.order(8)
def test_find_transactions(setup):

    driver = setup

    ap = AccountsPage(driver)
    fp = FindTransactionsPage(driver)

    ap.click_accounts_overview()

    time.sleep(2)

    account_number = ap.get_account_number()

    print("Captured account number:", account_number)

    fp.click_find_transactions()

    time.sleep(2)

    fp.select_account(account_number)

    fp.enter_amount()

    fp.click_find_by_amount()

    time.sleep(3)

    driver.save_screenshot("Screenshots/find_transactions_screenshot.png")

    logger.info("Transaction search completed")