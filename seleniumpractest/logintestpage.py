from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest
import time

url = 'https://practicetestautomation.com/practice-test-login/'
username = 'student'
password = 'Password123'

@pytest.fixture
def driver():
    driver = webdriver.Chrome()  # Default WebDriver without Service or Options
    driver.implicitly_wait(5)
    yield driver
    driver.quit()

def test_positive_login(driver):
    driver.get(url)
    driver.find_element(By.ID, 'username').send_keys(username)
    driver.find_element(By.ID, 'password').send_keys(password)
    driver.find_element(By.ID, 'submit').click()
    time.sleep(2)

    assert 'practicetestautomation.com/logged-in-successfully/' in driver.current_url
    page_source = driver.page_source
    assert ('Congratulations' in page_source) or ('successfully logged in' in page_source)
    log_out_button = driver.find_element(By.XPATH, "//a[text()='Log out']")
    assert log_out_button.is_displayed()

def test_negative_username(driver):
    driver.get(url)
    driver.find_element(By.ID, 'username').send_keys('incorrectUser')
    driver.find_element(By.ID, 'password').send_keys(password)
    driver.find_element(By.ID, 'submit').click()
    time.sleep(2)

    error_element = driver.find_element(By.ID, 'error')
    assert error_element.is_displayed()
    assert error_element.text == 'Your username is invalid!'

def test_negative_password(driver):
    driver.get(url)
    driver.find_element(By.ID, 'username').send_keys(username)
    driver.find_element(By.ID, 'password').send_keys('incorrectPassword')
    driver.find_element(By.ID, 'submit').click()
    time.sleep(2)

    error_element = driver.find_element(By.ID, 'error')
    assert error_element.is_displayed()
    assert error_element.text == 'Your password is invalid!'