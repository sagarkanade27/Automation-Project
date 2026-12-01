import time
import pytest
from selenium import webdriver

from pageObjects.Registration_page import RegistrationPage
from Utilities import Read_config
from Utilities.logger import LogGen

logger = LogGen.loggen()


@pytest.mark.order(1)
def test_registration():

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        driver.get(Read_config.ReadConfig.get_application_url())

        rp = RegistrationPage(driver)

        time.sleep(2)

        data = Read_config.ReadConfig.get_userdata()

        rp.registration(*data)

        time.sleep(2)

        rp.click_register()

        time.sleep(3)

        driver.save_screenshot("Screenshots/registration_screenshot.png")

        logger.info("Registration completed")

    finally:
        driver.quit()