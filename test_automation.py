import time
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")
    browser = webdriver.Chrome(options=options)
    wait = WebDriverWait(browser, 10)

    # Navigate directly to the login page via the Practice menu
    browser.get("https://practicetestautomation.com")
    time.sleep(0.5)

    wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "PRACTICE"))).click()
    time.sleep(0.5)

    wait.until(
        EC.element_to_be_clickable((By.LINK_TEXT, "Test Login Page"))
    ).click()
    time.sleep(0.5)

    yield browser
    browser.quit()


# Test Case 1: Positive LogIn test
def test_positive_login(driver):
    wait = WebDriverWait(driver, 10)

    driver.find_element(By.ID, "username").send_keys("student")
    time.sleep(0.5)

    driver.find_element(By.ID, "password").send_keys("Password123")
    time.sleep(0.5)

    driver.find_element(By.ID, "submit").click()
    time.sleep(0.5)

    # Wait until URL updates and verify success elements
    wait.until(EC.url_contains("://practicetestautomation.com"))

    heading = wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME, "post-title"))
    )
    assert heading.text == "Logged In Successfully"

    logout_button = driver.find_element(By.LINK_TEXT, "Log out")
    assert logout_button.is_displayed()
    time.sleep(0.5)


# Test Case 2 & 3: Negative username and Negative password tests
@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("incorrectUser", "Password123", "Your username is invalid!"),
        ("student", "incorrectPassword", "Your password is invalid!"),
    ],
)
def test_negative_login(driver, username, password, expected_error):
    wait = WebDriverWait(driver, 10)

    driver.find_element(By.ID, "username").send_keys(username)
    time.sleep(0.5)

    driver.find_element(By.ID, "password").send_keys(password)
    time.sleep(0.5)

    driver.find_element(By.ID, "submit").click()
    time.sleep(0.5)

    error_element = wait.until(EC.visibility_of_element_located((By.ID, "error")))
    assert error_element.is_displayed()
    assert error_element.text == expected_error
    time.sleep(0.5)
