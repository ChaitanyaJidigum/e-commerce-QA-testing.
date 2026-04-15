from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import config

def test_add_to_cart():
    driver = webdriver.Chrome()
    driver.get(config.BASE_URL)

    # Click first product
    driver.find_element(By.XPATH, "(//a[contains(text(),'MacBook')])[1]").click()

    # Add to cart
    driver.find_element(By.ID, "button-cart").click()

    time.sleep(2)

    success_msg = driver.find_element(By.CLASS_NAME, "alert-success").text

    assert "Success" in success_msg
    driver.quit()