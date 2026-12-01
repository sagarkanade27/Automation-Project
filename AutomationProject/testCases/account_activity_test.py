import time

import pytest

from pageObjects.accounts_page import AccountsPage
from Utilities.logger import LogGen

logger = LogGen.loggen()

@pytest.mark.order(4)
def test_account_activity(setup):

    driver = setup

    ap = AccountsPage(driver)

    ap.click_accounts_overview()

    time.sleep(2)

    account_number = ap.get_account_number()

    print("Captured account number:", account_number)

    ap.click_account(account_number)

    time.sleep(2)

    driver.save_screenshot("Screenshots/account_activity_screenshot.png")

    logger.info("Account activity checked")