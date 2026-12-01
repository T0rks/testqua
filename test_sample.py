import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By


@pytest.fixture(scope="function")
def driver():
    browser = webdriver.Chrome()
    browser.maximize_window()
    browser.implicitly_wait(10)
    yield browser

    browser.quit()


def test_login_flow(driver):
    driver.get('https://practicetestautomation.com/')
    time.sleep(0.5)

    driver.find_element(By.LINK_TEXT, "PRACTICE").click()
    time.sleep(0.5)

    driver.find_element(By.LINK_TEXT, "Test Login Page").click()
    time.sleep(0.5)

    driver.find_element(By.ID, "username").send_keys("student")
    time.sleep(0.5)
    driver.find_element(By.ID, 'password').send_keys("Password123")
    time.sleep(0.5)

    driver.find_element(By.ID, 'submit').click()
    time.sleep(0.5)

    assert "logged-in-successfully" in driver.current_url
    assert "Logged In Successfully" in driver.page_source


def test_case_2_negative_username(driver):
    driver.get('https://practicetestautomation.com/')
    time.sleep(0.5)

    driver.find_element(By.LINK_TEXT, "PRACTICE").click()
    time.sleep(0.5)

    driver.find_element(By.LINK_TEXT, "Test Login Page").click()
    time.sleep(0.5)


    driver.find_element(By.ID, "username").send_keys("incorrectUser")
    time.sleep(0.5)

    driver.find_element(By.ID, "password").send_keys("Password123")
    time.sleep(0.5)

    driver.find_element(By.ID, "submit").click()
    time.sleep(0.5)

    error_message = driver.find_element(By.ID, "error")
    assert error_message.is_displayed()
    assert error_message.text == "Your username is invalid!"


def test_case_3_negative_password(driver):
    driver.get('https://practicetestautomation.com/')
    time.sleep(0.5)

    driver.find_element(By.LINK_TEXT, "PRACTICE").click()
    time.sleep(0.5)

    driver.find_element(By.LINK_TEXT, "Test Login Page").click()
    time.sleep(0.5)

    driver.find_element(By.ID, "username").send_keys("student")
    time.sleep(0.5)

    driver.find_element(By.ID, "password").send_keys("incorrectPassword")
    time.sleep(0.5)

    driver.find_element(By.ID, "submit").click()
    time.sleep(0.5)

    error_message = driver.find_element(By.ID, "error")
    assert error_message.is_displayed()

    assert error_message.text == "Your password is invalid!"
