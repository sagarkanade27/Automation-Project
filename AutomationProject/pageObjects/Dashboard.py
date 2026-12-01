from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from pageObjects.Base_page import Base_page
from selenium.webdriver.support import expected_conditions as EC
class Dashboard(Base_page):
  account_confirmation= (By.XPATH,"//*[@id='rightPanel']/p")
  def __init__(self,driver):
      super().__init__(driver)
  def confirmation_text(self):
   text=self.get_text(self.account_confirmation)
   return text


account_confirmation = (
    By.XPATH, "//*[@id='rightPanel']/h1"
)


def confirmation_text(self):
    element = self.wait.until(
        EC.visibility_of_element_located(self.account_confirmation)
    )
    return element.text