import time
import pytest

from pageObjects.logout_page import LogoutPage
from Utilities.logger import LogGen

logger = LogGen.loggen()


@pytest.mark.order(12)
def test_logout(setup):

    driver = setup

    lp = LogoutPage(driver)

    lp.click_logout()

    time.sleep(2)

    driver.save_screenshot("Screenshots/logout_screenshot.png")

    logger.info("Logout completed")