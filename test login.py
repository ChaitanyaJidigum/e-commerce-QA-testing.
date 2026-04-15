from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import config

def test_valid_login():
    driver = webdriver.Chrome()
    driver.get(config.BASE_URL)

    # Click My Account
    driver.find_element(By.LINK_TEXT, "My Account").click()
    driver.find_element(By.LINK_TEXT, "Login").click()

    # Enter credentials
    driver.find_element(By.ID, "input-email").send_keys("test@test.com")
    driver.find_element(By.ID, "input-password").send_keys("password")

    # Click login
    driver.find_element(By.XPATH, "//input[@value='Login']").click()

    time.sleep(3)

    assert "My Account" in driver.title
    driver.quit()


def test_invalid_login():
    driver = webdriver.Chrome()
    driver.get(config.BASE_URL)

    driver.find_element(By.LINK_TEXT, "My Account").click()
    driver.find_element(By.LINK_TEXT, "Login").click()

    driver.find_element(By.ID, "input-email").send_keys("wrong@test.com")
    driver.find_element(By.ID, "input-password").send_keys("wrong")

    driver.find_element(By.XPATH, "//input[@value='Login']").click()

    error = driver.find_element(By.CLASS_NAME, "alert-danger").text

    assert "Warning" in error
    driver.quit()