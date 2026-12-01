import time

import pytest

from pageObjects.request_loan_page import RequestLoanPage
from Utilities.logger import LogGen

logger = LogGen.loggen()

@pytest.mark.order(11)
def test_loan_request_process(setup):

    driver = setup

    lp = RequestLoanPage(driver)

    lp.click_request_loan()

    time.sleep(2)

    lp.enter_loan_details()

    lp.select_first_account()

    lp.click_apply_now()

    time.sleep(2)

    driver.save_screenshot("Screenshots/loan_request_process_screenshot.png")

    logger.info("Loan request process completed")