
import pytest
from selenium import webdriver

from Utilities import Read_config


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        choices=["chrome", "edge"],
        help="Choose browser: chrome or edge"
    )


@pytest.fixture(scope="session")
def setup(request):

    browser = Read_config.ReadConfig.get_browser()

    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "edge":
        driver = webdriver.Edge()

    driver.maximize_window()
    driver.get(Read_config.ReadConfig.get_application_url())

    yield driver

    driver.quit()
