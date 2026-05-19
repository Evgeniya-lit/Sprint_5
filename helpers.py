import uuid
import locators
from selenium.webdriver.support import expected_conditions as ec
from constants import BASE_URL

def generate_unique_email():
    return f"user_{uuid.uuid4().hex[:8]}@example.com"

def generate_unique_ad_name():
    return f"Объявление_{uuid.uuid4().hex[:8]}"

def open_registration_form(driver, wait):
    driver.get(BASE_URL)
    wait.until(ec.element_to_be_clickable(locators.LOGIN_BUTTON)).click()
    wait.until(ec.visibility_of_element_located(locators.NO_ACCOUNT_BUTTON)).click()

def register_new_user(driver, wait, email, password):
    open_registration_form(driver, wait)
    wait.until(ec.visibility_of_element_located(locators.EMAIL)).send_keys(email)
    driver.find_element(*locators.PASSWORD).send_keys(password)
    driver.find_element(*locators.PASSWORD_CONFIRM).send_keys(password)
    driver.find_element(*locators.CREATE_ACCOUNT_BUTTON).click()
    wait.until(ec.visibility_of_element_located(locators.PROFILE_AVATAR))
    wait.until(ec.element_to_be_clickable(locators.LOGOUT_BUTTON)).click()
    wait.until(ec.visibility_of_element_located(locators.LOGIN_BUTTON))