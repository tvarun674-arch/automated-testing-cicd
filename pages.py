import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
class LoginPage:
    def __init__(self,driver): self.driver=driver
    def login(self,user,password):
        self.driver.get(os.getenv('TEST_URL','https://www.saucedemo.com/'))
        WebDriverWait(self.driver,15).until(EC.visibility_of_element_located((By.ID,'user-name'))).send_keys(user)
        self.driver.find_element(By.ID,'password').send_keys(password)
        self.driver.find_element(By.ID,'login-button').click()
