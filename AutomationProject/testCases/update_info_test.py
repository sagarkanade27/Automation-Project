import time

import pytest

from pageObjects.update_info_page import UpdateInfoPage
from Utilities.logger import LogGen

logger = LogGen.loggen()

@pytest.mark.order(9)
def test_update_info(setup):

    driver = setup

    up = UpdateInfoPage(driver)

    up.click_update_contact_info()

    time.sleep(2)

    up.update_customer_details()

    up.click_update_profile()

    time.sleep(2)

    driver.save_screenshot("Screenshots/update_info_screenshot.png")

    logger.info("Customer information updated")