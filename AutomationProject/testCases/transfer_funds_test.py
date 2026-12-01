import time

import pytest

from pageObjects.accounts_page import AccountsPage
from pageObjects.transfer_funds_page import TransferFundsPage
from Utilities.logger import LogGen

logger = LogGen.loggen()

@pytest.mark.order(6)
def test_transfer_funds(setup):

    driver = setup

    ap = AccountsPage(driver)
    tp = TransferFundsPage(driver)

    ap.click_accounts_overview()

    time.sleep(2)

    account_number = ap.get_account_number()

    print("Captured account number:", account_number)

    tp.click_transfer_funds()

    time.sleep(2)

    tp.enter_amount()

    tp.select_from_account(account_number)

    tp.select_to_account()

    tp.click_transfer()

    time.sleep(3)

    driver.save_screenshot("Screenshots/transfer_funds_screenshot.png")

    logger.info("Transfer funds operation completed")