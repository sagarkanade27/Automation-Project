import time

import pytest

from pageObjects.accounts_page import AccountsPage
from Utilities.logger import LogGen

logger = LogGen.loggen()

@pytest.mark.order(5)
def test_accounts_overview(setup):

    driver = setup

    ap = AccountsPage(driver)

    ap.click_accounts_overview()

    time.sleep(2)

    account_number = ap.get_account_number()

    print("Captured account number:", account_number)

    driver.save_screenshot("account_overview_screenshot1.png")

    ap.click_account(account_number)

    time.sleep(2)

    driver.save_screenshot("Screenshots/account_overview_screenshot2.png")

    logger.info("Account overview checked")