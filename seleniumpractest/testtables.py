import pytest
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import Select
import time

URL = "https://practicetestautomation.com/practice-test-table/"

@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.get(URL)
    yield driver
    driver.quit()

def test_case1(driver):
    #select java radio button using index
    language_filter = driver.find_elements(By.NAME, "lang") #name of the radio button
    language_filter[1].click()

    #finds all <tr> (table row) elements inside the <tbody> (table body which contains all the values) of the table with id="courses_table".
    rows = driver.find_elements(By.XPATH, "//*[@id='courses_table']/tbody/tr")

    for row in rows: #starts iterating one row at a time
        if not row.is_displayed(): #skips row hidden by the radio button filter
            continue

        language_cell = row.find_element(By.XPATH,  "./td[@data-col='language']")
        assert language_cell.text == "Java"

def test_case2(driver):
    level_bttn = driver.find_elements(By.NAME, "level")
    level_bttn[1].click()
    level_bttn[2].click()

    rows = driver.find_elements(By.XPATH, "//*[@id='courses_table']/tbody/tr")

    for row in rows:  #starts iterating one row at a time
        if not row.is_displayed():  #skips row hidden by the radio button filter
            continue

        language_cell = row.find_element(By.XPATH, "./td[@data-col='level']")
        assert language_cell.text == "Beginner"

def test_case3(driver):
    option_dropdown = driver.find_elements(By.XPATH, "//*[@id='enrollDropdown']/div")
    option_dropdown[0].click()

    option_10 = driver.find_element(By.XPATH, "//*[@id='enrollDropdown']/ul/li[3]")
    option_10.click()

    rows = driver.find_elements(By.XPATH, "//*[@id='courses_table']/tbody/tr")
    for row in rows:
        if not row.is_displayed():
            continue

        enroll_cell = row.find_element(By.XPATH, "//*[@data-col='enrollments']")
        enroll_text = enroll_cell.text

def test_case4(driver):
    language_filter = driver.find_elements(By.NAME, "lang")
    language_filter[2].click()

    level_bttn = driver.find_elements(By.NAME, "level")
    level_bttn[1].click()
    level_bttn[2].click()

    option_dropdown = driver.find_elements(By.XPATH, "//*[@id='enrollDropdown']/div")
    option_dropdown[0].click()

    option_10 = driver.find_element(By.XPATH, "//*[@id='enrollDropdown']/ul/li[3]")
    option_10.click()

    rows = driver.find_elements(By.XPATH, "//*[@id='courses_table']/tbody/tr")

    for row in rows:
        if not row.is_displayed():
            continue

        language_cell = row.find_element(By.XPATH, "./td[@data-col='language']")
        # make sure the language text is Java
        assert language_cell.text == "Python"

        enroll_cell = row.find_element(By.XPATH, "./td[@data-col='enrollments']")
        enroll_text = enroll_cell.text
        # e.g. "10,000", "15,500", "7,000"
        # NEXT STEP: convert enroll_text to a number and compare to 10000

def test_case5(driver):
    language_filter = driver.find_elements(By.NAME, "lang")
    language_filter[2].click()

    level_btn = driver.find_elements(By.NAME, "level")
    level_btn[0].click()

    level_btn = driver.find_elements(By.NAME, "level")
    level_btn[1].click()

    rows = driver.find_elements(By.XPATH, "//*[@id='courses_table']/tbody/tr")

    for row in rows:
        if not row.is_displayed():

            empty_cell = row.find_element(By.XPATH, "//*[@id='noData']")
            assert empty_cell.is_displayed()
            assert empty_cell.text == "No matching courses."

def test_case6(driver):
    language_filter = driver.find_elements(By.NAME, "lang")
    language_filter[2].click()

    reset_btn = driver.find_element(By.ID, "resetFilters")
    assert reset_btn.is_displayed()

    reset_btn.click()

    #long form with loops for robust verification

    # reset_bttn = driver.find_elements(By.XPATH, "//*[@id='resetFilters']")
    # visible_resetbttn = next(btn for btn in reset_bttn if
    #                         btn.is_displayed())  # next takes the first item produced by the loop and stops when the button is visible

    # # long form
    # visible_save = None
    # for btn in reset_bttn:
    #     if btn.is_displayed():
    #         visible_save = btn
    #         break

    # visible_resetbttn.click()

    #verify language is any
    language_filter = driver.find_elements(By.NAME, "lang")
    assert language_filter[0].is_selected()

    #verify all level checkbox are checked
    level_btns = driver.find_elements(By.NAME, "level")
    for level in level_btns:
        assert level.is_selected()

    #verify minimum enrollment is any
    option_dropdown = driver.find_element(By.CLASS_NAME, "dropdown-button")
    select_dropdown = option_dropdown.get_attribute("value")
    assert not select_dropdown

    # verify reset is hidden
    reset_btn = driver.find_element(By.ID, "resetFilters")
    assert not reset_btn.is_displayed()

    #verify rows are visible
    rows = driver.find_elements(By.XPATH, "//*[@id='courses_table']/tbody/tr")
    for row in rows:
        assert row.is_displayed()

def test_case7(driver):

    sort_by = driver.find_elements(By.XPATH, "//*[@id='sortBy']")
    sort_by[0].click()

    sort_enroll = driver.find_element(By.XPATH, "//*[@id='sortBy']/option[5]")
    sort_enroll.click()

    rows = driver.find_elements(By.XPATH, "//*[@id='courses_table']/tbody/tr")

    enroll_numbers = [] #list to later store int
    for row in rows:
        if not row.is_displayed():
            continue
        enroll_cell = row.find_element(By.XPATH, "./td[@data-col='enrollments']") #store and find the enrollments cell in the tr if the row is visible
        text = enroll_cell.text  #read text inside enrollment cell
        num = int(text.replace(",", "")) #turns enrollment cell string into int so it reads it as an integer
        enroll_numbers.append(num) #place the converted string into the list created earlier

        #verify ascending numeric order
    assert enroll_numbers == sorted(enroll_numbers)

def test_case8(driver):
    sort_by = driver.find_elements(By.XPATH, "//*[@id='sortBy']")
    sort_by[0].click()

    sort_enroll = driver.find_element(By.XPATH, "//*[@id='sortBy']/option[2]")
    sort_enroll.click()

    rows = driver.find_elements(By.XPATH, "//*[@id='courses_table']/tbody/tr")
    course_names = []

    for row in rows:
        if not row.is_displayed():
            continue
        cn_cell = row.find_element(By.XPATH, "./td[@data-col='course']") #store and find the enrollments cell in the tr if the row is visible
        text = cn_cell.text
        course_names.append(text)

        assert course_names == sorted(course_names)




