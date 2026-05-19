import locators
from selenium.webdriver.support import expected_conditions as ec
from constants import REGISTRATION_URL
from helpers import generate_unique_email
from helpers import open_registration_form

class TestRegistration:

    def test_successful_registration(self, driver, wait):
        open_registration_form(driver, wait)
        unique_email = generate_unique_email()
        wait.until(ec.visibility_of_element_located(locators.EMAIL)).send_keys(unique_email)
        driver.find_element(*locators.PASSWORD).send_keys("Password123")
        driver.find_element(*locators.PASSWORD_CONFIRM).send_keys("Password123")
        wait.until(ec.element_to_be_clickable(locators.CREATE_ACCOUNT_BUTTON)).click()
        assert wait.until(ec.visibility_of_element_located(locators.PROFILE_AVATAR)).is_displayed()
        assert driver.find_element(*locators.PROFILE_NAME).text == 'User.'
        assert driver.current_url == REGISTRATION_URL

    def test_registration_with_invalid_email(self, driver, wait):
        open_registration_form(driver, wait)
        wait.until(ec.visibility_of_element_located(locators.EMAIL)).send_keys("user_email")
        driver.find_element(*locators.PASSWORD).send_keys("Password123")
        driver.find_element(*locators.PASSWORD_CONFIRM).send_keys("Password123")
        driver.find_element(*locators.CREATE_ACCOUNT_BUTTON).click()
        assert wait.until(ec.visibility_of_element_located(locators.ERROR_SPAN)).text == 'Ошибка'
        assert driver.find_element(*locators.EMAIL_ERROR).is_displayed()
        assert driver.find_element(*locators.PASSWORD_ERROR).is_displayed()
        assert driver.find_element(*locators.SUBMIT_PASSWORD_ERROR).is_displayed()

    def test_registration_existing_user(self, driver, wait, registered_user):
        open_registration_form(driver, wait)
        wait.until(ec.visibility_of_element_located(locators.EMAIL)).send_keys(registered_user["email"])
        driver.find_element(*locators.PASSWORD).send_keys(registered_user["password"])
        driver.find_element(*locators.PASSWORD_CONFIRM).send_keys(registered_user["password"])
        driver.find_element(*locators.CREATE_ACCOUNT_BUTTON).click()
        assert wait.until(ec.visibility_of_element_located(locators.ERROR_SPAN)).text == 'Ошибка'
        assert driver.find_element(*locators.EMAIL_ERROR).is_displayed()
        assert driver.find_element(*locators.PASSWORD_ERROR).is_displayed()
        assert driver.find_element(*locators.SUBMIT_PASSWORD_ERROR).is_displayed()