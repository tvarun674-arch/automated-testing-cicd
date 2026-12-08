from pages import LoginPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
def test_valid_login(driver):
    LoginPage(driver).login('standard_user','secret_sauce')
    WebDriverWait(driver,15).until(EC.url_contains('inventory.html'))
def test_locked_user(driver):
    LoginPage(driver).login('locked_out_user','secret_sauce')
    assert 'locked out' in WebDriverWait(driver,15).until(EC.visibility_of_element_located((By.CSS_SELECTOR,'[data-test="error"]'))).text
