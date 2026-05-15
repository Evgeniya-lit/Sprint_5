import pytest
import uuid
import locators
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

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
def open_registration_form(driver, wait):
    def _open():
        driver.get("https://qa-desk.education-services.ru/")
        wait.until(ec.element_to_be_clickable(locators.LOGIN_BUTTON)).click()
        wait.until(ec.visibility_of_element_located(locators.NO_ACCOUNT_BUTTON)).click()
    return _open

@pytest.fixture
def unique_email():
    new_email = f"user_{uuid.uuid4().hex[:8]}@example.com"
    return new_email

@pytest.fixture
def registered_user(driver, wait, open_registration_form):
    email = f"user_{uuid.uuid4().hex[:8]}@example.com"
    password = "Password123!"
    open_registration_form()
    wait.until(ec.visibility_of_element_located(locators.EMAIL)).send_keys(email)
    driver.find_element(*locators.PASSWORD).send_keys(password)
    driver.find_element(*locators.SUBMIT_PASSWORD).send_keys(password)
    driver.find_element(*locators.CREATE_ACCOUNT_BUTTON).click()
    wait.until(ec.visibility_of_element_located(locators.PROFILE_AVATAR))
    wait.until(ec.element_to_be_clickable(locators.LOGOUT_BUTTON)).click()
    wait.until(ec.visibility_of_element_located(locators.LOGIN_BUTTON))
    return {"email": email, "password": password}
