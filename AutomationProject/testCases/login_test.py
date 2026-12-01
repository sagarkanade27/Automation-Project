import os
import pytest

from pageObjects.login_page import loginpage
from Utilities.readExcel import ReadExcel


login_data = ReadExcel.get_test_data("LoginData")


@pytest.mark.login
@pytest.mark.parametrize("data", login_data)
def test_login(setup, data):

    driver = setup

    os.makedirs("Screenshots", exist_ok=True)

    page = loginpage(driver)

    page.login(
        data["username"],
        data["password"]
    )
    page.click_login()
    driver.save_screenshot(
        "Screenshots/login_screenshot.png"
    )