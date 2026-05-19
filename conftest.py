import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from helpers import generate_unique_email
from helpers import register_new_user

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture
def wait(driver):
    return WebDriverWait(driver, 10)

@pytest.fixture
def registered_user(driver, wait):
    email = generate_unique_email()
    password = "Password123!"
    register_new_user(driver, wait, email, password)
    return {"email": email, "password": password}
