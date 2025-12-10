import pytest
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait #allows the test to wait for certain elements to show up to prevent error
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, InvalidElementStateException, ElementNotInteractableException, StaleElementReferenceException, TimeoutException
from selenium.common.exceptions import TimeoutException
import time

URL = "https://practicetestautomation.com/practice-test-exceptions/"

@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.get(URL)
    yield driver
    driver.quit()

def test_case1(driver):
    add_bttn = driver.find_element(By.NAME, "Add")
    add_bttn.click()

    with pytest.raises(NoSuchElementException):
        driver.find_element(By.ID, "row2")

# def test_case1_2(driver):
#     add_bttn = driver.find_element(By.NAME, "Add")
#     add_bttn.click()
#
#     row2_input = WebDriverWait(driver, 10).until(  # waits for row2 to appear thats why webdriverwait is imported
#         EC.visibility_of_element_located((By.ID, "row2"))
#     )
#     assert row2_input.is_displayed()


def test_case2(driver):

    add_bttn = driver.find_element(By.NAME, "Add")
    add_bttn.click()

    with pytest.raises(NoSuchElementException):
        driver.find_element(By.ID, "row2")

    # row2_div = WebDriverWait(driver, 10).until( #wait for the row2 to prevent timeout
    #     EC.visibility_of_element_located((By.ID, "row2"))
    # )
    #
    # # second row text input
    # second_input = row2_div.find_element(By.XPATH, "//*[@id='row2']/input")
    # second_input.send_keys("Burger")
    #
    # save_bttn = driver.find_elements(By.NAME, "Save")
    # visible_savebttn = next(btn for btn in save_bttn if btn.is_displayed()) #next takes the first item produced by the loop and stops when the button is visible
    #
    # #long form
    # visible_save = None
    # for btn in save_bttn:
    #     if btn.is_displayed():
    #         visible_save = btn
    #         break
    #
    # visible_savebttn.click()
    #
    # confirmation_text = WebDriverWait(driver, 10).until(
    #     EC.visibility_of_element_located((By.ID, "confirmation"))
    # ).text
    #
    # assert "Row 2" in confirmation_text

def test_case3(driver):
    input_field = driver.find_element(By.CLASS_NAME, "input-field")
    assert not input_field.is_enabled()

    with pytest.raises(InvalidElementStateException):
        input_field.clear()

    with pytest.raises(ElementNotInteractableException):
        input_field.send_keys("Hotdog")

    # input_field = driver.find_element(By.CLASS_NAME, "input-field")
    # assert not input_field.is_enabled() #confirm the input field is disabled
    #
    # # click edit to enable input field again
    # edit_btn = driver.find_element(By.ID, "edit_btn")
    # edit_btn.click()
    #
    # enabled_input = WebDriverWait(driver, 10).until(
    #     EC.element_to_be_clickable((By.CLASS_NAME, "input-field"))
    # )
    # enabled_input.clear()
    # enabled_input.send_keys("Hotdog")
    # assert enabled_input.get_attribute("value") == "Hotdog"

def test_case4(driver):
    instructions = driver.find_element(By.ID, "instructions")

    driver.find_element(By.NAME, "Add").click()

    with pytest.raises(StaleElementReferenceException):
        instructions.is_displayed()

    # strelems = driver.find_elements(By.ID, "instructions")
    # assert len(strelems) == 0   #verify that instructions are removed after adding

def test_case5(driver):
    add_bttn = driver.find_element(By.NAME, "Add")
    add_bttn.click()

    with pytest.raises(TimeoutException):
        WebDriverWait(driver, 3).until(
            EC.visibility_of_element_located((By.XPATH, "//*[@id='row2']/input"))
        )

    # try:
    #     WebDriverWait(driver, 3).until(
    #         EC.visibility_of_element_located((By.XPATH, "//*[@id='row2']/input"))
    #     )
    #     assert False, "Expected TimeoutException but wait finished successfully"
    # except TimeoutException:
    #     pass



