import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import Select
import time

URL = "https://training.qaonlinetraining.com/testPage.php"

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get(URL)
    driver.maximize_window()
    yield driver
    driver.quit()

def test_radio(driver):
    # select the "male" radio by name + value
    male_radio = driver.find_element(By.XPATH, "//input[@name='gender' and @value='male']")
    male_radio.click()
    assert male_radio.is_selected()

    #using index
    # radio_option = driver.find_elements(By.NAME, "gender")
    # radio_option[1].click()
    # assert radio_option[1].is_selected()

def test_checkbox(driver):
    option_checkbox=driver.find_element(By.NAME, "bike")
    option_checkbox.click()

    #using index
    # checkboxes = driver.find_elements(By.NAME, "vehicle")
    # checkboxes[0].click()  # first checkbox
    # # checkboxes[1].click()  # second, etc.

def test_dropdown(driver):
    option_dropdown=driver.find_element(By.NAME, "country")
    dropdown = Select(option_dropdown)
    dropdown.select_by_value('USA')
    dropdown.select_by_index(0) #using index
    assert dropdown.first_selected_option.text == 'USA'

def test_dropdown_scroll(driver):
    dropdown_option = driver.find_element(By.NAME, "skill")
    dropdown = Select(dropdown_option)
    dropdown.select_by_value('db')
    dropdown.select_by_index(2)
    assert dropdown.first_selected_option.text == 'Database'

def test_button(driver):
    driver.find_element(By.NAME, "submit").click()
    assert driver.find_element(By.NAME, "submit").is_displayed()

def test_alert_box(driver):
    driver.find_element(By.ID, "alert").click()
    alert = driver.switch_to.alert # switch focus to js alert window

    text = alert.text  #check alert text
    print("Alert text: ", text )

    alert.accept() #accept the alert


# def test_right_click_area(driver):
#     # find the element where we want to right click
#     right_click_element = driver.find_element(By.ID, "rightClick")  # change ID if needed
#
#     # create ActionChains object to do advanced mouse actions
#     actions = ActionChains(driver)
#
#     # perform a right click (context click) on that element
#     actions.context_click(right_click_element).perform()


# def test_mouse_over_menu(driver):
#     # find the element we want to hover over
#     menu_element = driver.find_element(By.ID, "menu")  # change ID to match your page
#
#     # create ActionChains object
#     actions = ActionChains(driver)
#
#     # move the mouse over the element (hover)
#     actions.move_to_element(menu_element).perform()


# def test_drag_and_drop_box(driver):
#     # find the element we want to drag
#     source = driver.find_element(By.ID, "draggable")   # change ID to match your page
#
#     # find the element where we want to drop
#     target = driver.find_element(By.ID, "droppable")   # change ID to match your page
#
#     # create ActionChains object
#     actions = ActionChains(driver)
#
#     # drag source element and drop it on target element
#     actions.drag_and_drop(source, target).perform()






