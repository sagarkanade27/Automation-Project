# PARABANK AUTOMATION TESTING PROJECT

## 1. Project Overview

This project is an Automation Testing Project developed using Python, Selenium WebDriver and Pytest.

The main objective is to automate the functional testing of the ParaBank banking application.

The project follows the Page Object Model (POM) design pattern. Each application page and each testing functionality is maintained in a separate Python file.

**Application URL:** https://parabank.parasoft.com/parabank/index.htm

---

## 2. Technologies Used

- Python
- Selenium WebDriver
- Pytest
- Pytest HTML Report
- Page Object Model (POM)
- PyCharm
- Chrome Browser
- Microsoft Edge Browser
- Python Logging

---

## 3. Complete Project Structure

```text
AutomationProject/
│
├── pageObjects/
│   ├── Base_page.py
│   ├── login_page.py
│   ├── Registration_page.py
│   ├── Dashboard.py
│   ├── Account_overview_page.py
│   ├── Transfer_funds_page.py
│   ├── Bill_pay_page.py
│   ├── Find_transactions_page.py
│   ├── Update_info_page.py
│   └── Request_loan_page.py
│
├── testCases/
│   ├── login_test.py
│   ├── registration_test.py
│   ├── account_overview_test.py
│   ├── transfer_funds_test.py
│   ├── bill_pay_test.py
│   ├── find_transactions_test.py
│   ├── update_info_test.py
│   ├── request_loan_test.py
│   └── logout_test.py
│
├── Utilities/
│   └── logger.py
│
├── Screenshots/
│
├── Reports/
│
├── Logs/
│
├── conftest.py
├── pytest.ini
└── README.md
```

### Folder Explanation

**pageObjects:** Contains separate Python classes for each application page. It stores locators and page actions.

**testCases:** Contains individual test files for each functionality.

**Utilities:** Contains reusable utility files such as the logger.

**Screenshots:** Stores all screenshots captured during test execution.

**Reports:** Stores the HTML execution report.

**Logs:** Stores automation execution logs.

---

## 4. Installation and Setup

### Step 1: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment in Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 2: Install Required Packages

```bash
pip install selenium
pip install pytest
pip install pytest-html
```

### Step 3: Check Installed Versions

```bash
python --version
```

```bash
pytest --version
```

```bash
pip show selenium
```

```bash
pip show pytest-html
```

---

## 5. Browser Configuration – conftest.py

The `conftest.py` file contains the browser setup and teardown fixture.

It supports Chrome as the default browser and Edge as an optional browser.

```python
import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        choices=["chrome", "edge"],
        help="Choose browser: chrome or edge"
    )


@pytest.fixture
def setup(request):

    browser = request.config.getoption("--browser")

    if browser == "chrome":
        driver = webdriver.Chrome()

    elif browser == "edge":
        driver = webdriver.Edge()

    driver.maximize_window()
    driver.implicitly_wait(10)

    driver.get(
        "https://parabank.parasoft.com/parabank/index.htm"
    )

    yield driver

    driver.quit()
```

### Explanation

- `pytest_addoption()` adds the browser selection option.
- `request.config.getoption()` gets the selected browser.
- `webdriver.Chrome()` launches Chrome.
- `webdriver.Edge()` launches Edge.
- `maximize_window()` maximizes the browser.
- `implicitly_wait(10)` sets the implicit wait.
- `yield driver` provides the browser to the test.
- `driver.quit()` closes the browser after execution.

---

## 6. Pytest Configuration – pytest.ini

This file contains test markers and execution settings.

```ini
[pytest]

addopts = -v -s --html=Reports/reports.html --self-contained-html

markers =
    login: Login test cases
    registration: Registration test cases
    account: Account overview test cases
    transfer: Transfer funds test cases
    billpay: Bill payment test cases
    transactions: Find transactions test cases
    updateinfo: Update contact information test cases
    loan: Request loan test cases
    logout: Logout test cases
```

### Explanation

- `-v`: Displays detailed test execution results.
- `-s`: Displays print statements in the terminal.
- `--html`: Generates the HTML report.
- `--self-contained-html`: Generates a standalone HTML report.
- `markers`: Categorizes test cases based on functionality.

---

## 7. Page Object Model (POM)

Page Object Model is a design pattern used in Selenium automation testing.

In this pattern, each application page is represented by a separate Python class.

### Advantages

1. Code reusability.
2. Easy maintenance.
3. Better code organization.
4. Reduced code duplication.
5. Easy identification of errors.

### Base_page.py

This file contains common Selenium actions that can be reused by other page classes.

```python
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Base_page:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def click_element(self, locator):

        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        element.click()

    def enter_text(self, locator, value):

        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )

        element.clear()
        element.send_keys(value)

    def get_text(self, locator):

        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )

        return element.text
```

### login_page.py

Contains login page locators and login actions.

```python
from selenium.webdriver.common.by import By
from pageObjects.Base_page import Base_page


class LoginPage(Base_page):

    username = (By.NAME, "username")
    password = (By.NAME, "password")

    login_button = (
        By.XPATH, "//input[@value='Log In']"
    )

    def login(self, user, password_value):

        self.enter_text(self.username, user)

        self.enter_text(
            self.password, password_value
        )

        self.click_element(self.login_button)
```

### Registration_page.py

Contains registration page locators and registration actions.

```python
from selenium.webdriver.common.by import By
from pageObjects.Base_page import Base_page


class RegistrationPage(Base_page):

    first_name = (By.ID, "customer.firstName")
    last_name = (By.ID, "customer.lastName")
    address = (By.ID, "customer.address.street")
    city = (By.ID, "customer.address.city")
    state = (By.ID, "customer.address.state")
    zip_code = (By.ID, "customer.address.zipCode")
    phone = (By.ID, "customer.phoneNumber")
    ssn = (By.ID, "customer.ssn")
    username = (By.ID, "customer.username")
    password = (By.ID, "customer.password")
    confirm_password = (By.ID, "repeatedPassword")

    register_button = (
        By.XPATH, "//input[@value='Register']"
    )

    def register_user(self, data):

        self.enter_text(self.first_name, data["first_name"])
        self.enter_text(self.last_name, data["last_name"])
        self.enter_text(self.address, data["address"])
        self.enter_text(self.city, data["city"])
        self.enter_text(self.state, data["state"])
        self.enter_text(self.zip_code, data["zip_code"])
        self.enter_text(self.phone, data["phone"])
        self.enter_text(self.ssn, data["ssn"])
        self.enter_text(self.username, data["username"])
        self.enter_text(self.password, data["password"])
        self.enter_text(self.confirm_password, data["password"])

        self.click_element(self.register_button)
```

### Dashboard.py

Contains navigation links for different banking functionalities.

```python
from selenium.webdriver.common.by import By
from pageObjects.Base_page import Base_page


class Dashboard(Base_page):

    accounts = (By.LINK_TEXT, "Accounts Overview")
    transfer = (By.LINK_TEXT, "Transfer Funds")
    bill_pay = (By.LINK_TEXT, "Bill Pay")
    transactions = (By.LINK_TEXT, "Find Transactions")
    update_info = (By.LINK_TEXT, "Update Contact Info")
    loan = (By.LINK_TEXT, "Request Loan")
    logout_link = (By.LINK_TEXT, "Log Out")

    def open_accounts(self):
        self.click_element(self.accounts)

    def open_transfer(self):
        self.click_element(self.transfer)

    def open_bill_pay(self):
        self.click_element(self.bill_pay)

    def open_transactions(self):
        self.click_element(self.transactions)

    def open_update_info(self):
        self.click_element(self.update_info)

    def open_loan(self):
        self.click_element(self.loan)

    def logout(self):
        self.click_element(self.logout_link)
```

### Other Page Object Files

The following files maintain their respective page locators and actions separately:

- `Account_overview_page.py`
- `Transfer_funds_page.py`
- `Bill_pay_page.py`
- `Find_transactions_page.py`
- `Update_info_page.py`
- `Request_loan_page.py`

Each class should inherit from `Base_page` and contain only the locators and methods for its respective application page.

---

## 8. Test Cases

Every functionality has a separate test file.

| Test file | Functionality |
|---|---|
| login_test.py | Login |
| registration_test.py | Registration |
| account_overview_test.py | Account overview |
| transfer_funds_test.py | Transfer funds |
| bill_pay_test.py | Bill payment |
| find_transactions_test.py | Find transactions |
| update_info_test.py | Update contact information |
| request_loan_test.py | Request loan |
| logout_test.py | Logout |

### Example: login_test.py

```python
import os
import pytest

from pageObjects.login_page import loginpage


@pytest.mark.login
def test_login(setup):

    driver = setup

    os.makedirs("Screenshots", exist_ok=True)

    page = loginpage(driver)

    page.login(
        "YOUR_USERNAME",
        "YOUR_PASSWORD"
    )
    page.click_login()
    driver.save_screenshot(
        "Screenshots/login_screenshot.png"
    )
```

### Example: registration_test.py

```python
import os
import pytest

from selenium.webdriver.common.by import By
from pageObjects.Registration_page import RegistrationPage


@pytest.mark.registration
def test_registration(setup):

    driver = setup

    os.makedirs("Screenshots", exist_ok=True)

    driver.find_element(
        By.LINK_TEXT, "Register"
    ).click()

    data = {
        "first_name": "Sagar",
        "last_name": "Kanade",
        "address": "Main Road",
        "city": "Belagavi",
        "state": "Karnataka",
        "zip_code": "590001",
        "phone": "9876543210",
        "ssn": "123456789",
        "username": "unique_test_user",
        "password": "Test@123"
    }

    page = RegistrationPage(driver)

    page.register_user(data)

    driver.save_screenshot(
        "Screenshots/registration_screenshot.png"
    )
```

**Important:** The remaining functionality-specific test scripts belong in their individual files listed above. Use the corresponding page-object classes for their locators and actions. The examples here are reference code, not a verified copy of every test in your current project.

---

## 9. Screenshot Implementation

All screenshots are stored inside the Screenshots folder.

Create the folder automatically:

```python
import os

os.makedirs("Screenshots", exist_ok=True)
```

Capture a screenshot:

```python
driver.save_screenshot(
    "Screenshots/login_screenshot.png"
)
```

Example screenshot names:

```text
Screenshots/
    login_screenshot.png
    registration_screenshot.png
    account_overview_screenshot.png
    transfer_funds_screenshot.png
    bill_pay_screenshot.png
    find_transactions_screenshot.png
    update_info_screenshot.png
    request_loan_screenshot.png
    logout_screenshot.png
```

---

## 10. Logging Implementation

Logging is used to record test execution information, warnings and errors.

### Utilities/logger.py

```python
import logging
import os


class LogGen:

    @staticmethod
    def loggen():

        os.makedirs("Logs", exist_ok=True)

        logger = logging.getLogger(
            "AutomationLogger"
        )

        logger.setLevel(logging.INFO)

        if not logger.handlers:

            file_handler = logging.FileHandler(
                "./Logs/automation.log"
            )

            formatter = logging.Formatter(
                "%(asctime)s - %(levelname)s - %(message)s"
            )

            file_handler.setFormatter(formatter)

            logger.addHandler(file_handler)

        return logger
```

### Using the Logger

```python
from Utilities.logger import LogGen

logger = LogGen.loggen()

logger.info("Automation project started")
logger.warning("This is a warning")
logger.error("This is an error")
```

Log file location:

```text
Logs/automation.log
```

---

## 11. HTML Report Generation

The project uses the Pytest HTML plugin to generate execution reports.

Report location:

```text
Reports/reports.html
```

The report contains:

- Total test cases.
- Passed test cases.
- Failed test cases.
- Skipped test cases.
- Test execution details.

Open `Reports/reports.html` in a web browser to view the report.

---

## 12. Execution Commands

Run all test cases:

```bash
python -m pytest
```

Run only login test cases:

```bash
python -m pytest -m login
```

Run only registration test cases:

```bash
python -m pytest -m registration
```

Run account overview tests:

```bash
python -m pytest -m account
```

Run transfer funds tests:

```bash
python -m pytest -m transfer
```

Run bill payment tests:

```bash
python -m pytest -m billpay
```

Run find transactions tests:

```bash
python -m pytest -m transactions
```

Run update information tests:

```bash
python -m pytest -m updateinfo
```

Run loan request tests:

```bash
python -m pytest -m loan
```

Run logout tests:

```bash
python -m pytest -m logout
```

### Run using Chrome

Chrome is the default browser:

```bash
python -m pytest --browser chrome
```

### Run using Edge

```bash
python -m pytest --browser edge
```

### Run a Particular Test File

```bash
python -m pytest testCases/login_test.py
```

```bash
python -m pytest testCases/registration_test.py
```

```bash
python -m pytest testCases/transfer_funds_test.py
```

### Run with Detailed Terminal Output

```bash
python -m pytest -v -s
```

### Run and Generate HTML Report

```bash
python -m pytest --html=Reports/reports.html --self-contained-html
```

The pytest.ini configuration already includes the HTML report command, so you do not need to specify it every time.

---

## 13. Common Issues and Solutions

**1. NoSuchElementException**

- Check the XPath or locator.
- Make sure the page has loaded.
- Check whether login is required.

**2. Browser does not open**

- Check Selenium installation.
- Check whether the browser is installed.
- Check the browser setup in conftest.py.

**3. HTML report is not generated**

- Check whether pytest-html is installed.
- Create the Reports folder.
- Check pytest.ini configuration.

**4. Screenshot is not saved**

- Check the Screenshots folder.
- Check the screenshot file path.
- Use os.makedirs() before saving screenshots.

**5. --browser is unrecognized**

- Check that pytest_addoption() is present in conftest.py.
- Keep conftest.py in the project root directory.
- Run pytest from the project root.

**6. Account number changes**

Capture the account number dynamically from the Accounts Overview page instead of using a fixed account number.

**7. Test requires login**

Each test using the normal function-scoped setup fixture starts a new browser. Log in within that test or implement a suitable authenticated fixture before accessing protected banking functions.

---

## 14. Project Execution Workflow

1. Open the AutomationProject in PyCharm.
2. Activate the virtual environment.
3. Install the required packages.
4. Check conftest.py and pytest.ini.
5. Run the required test cases.
6. Capture screenshots.
7. Check the terminal execution results.
8. Open the HTML report.
9. Check the Logs folder for execution messages.

---

## 15. Conclusion

This ParaBank Automation Testing Project demonstrates the automation of banking application functionalities using Python, Selenium WebDriver and Pytest.

The Page Object Model design pattern helps maintain separate page classes and reusable methods.

Individual test files make it easier to execute and debug each functionality.

The project also uses screenshots, logging and HTML reports to maintain test execution evidence and results.

**Project folders:**

- pageObjects – Page classes
- testCases – Test scripts
- Utilities – Reusable utilities
- Screenshots – Captured screenshots
- Reports – HTML execution report
- Logs – Execution log files

**End of README.md**