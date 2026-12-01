import time

import pytest

from pageObjects.accounts_page import AccountsPage
from pageObjects.open_new_account_page import OpenNewAccountPage
from Utilities.logger import LogGen

logger = LogGen.loggen()

@pytest.mark.order(3)
def test_open_new_account(setup):

    driver = setup

    ap = AccountsPage(driver)
    op = OpenNewAccountPage(driver)

    ap.click_accounts_overview()

    time.sleep(2)

    account_number = ap.get_account_number()

    print("Captured account number:", account_number)

    op.click_open_new_account()

    time.sleep(2)

    op.select_account_type()

    op.select_from_account(account_number)

    time.sleep(1)

    op.click_open_account()

    time.sleep(2)

    new_account_number = op.get_new_account_number()

    print("New account number:", new_account_number)

    driver.save_screenshot("Screenshots/open_new_account_screenshot.png")

    logger.info("New account opened")