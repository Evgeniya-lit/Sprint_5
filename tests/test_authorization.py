from selenium.webdriver.support import expected_conditions as ec
import locators
from constants import BASE_URL
from constants import LOGIN_URL
class TestAuth:

    def test_login_user(self, driver, wait, registered_user):
        driver.get(BASE_URL)
        wait.until(ec.element_to_be_clickable(locators.LOGIN_BUTTON)).click()
        wait.until(ec.visibility_of_element_located(locators.EMAIL)).send_keys(registered_user["email"])
        driver.find_element(*locators.PASSWORD).send_keys(registered_user["password"])
        driver.find_element(*locators.SUBMIT_LOGIN_BUTTON).click()
        assert wait.until(ec.visibility_of_element_located(locators.PROFILE_AVATAR)).is_displayed()
        assert driver.find_element(*locators.PROFILE_NAME).text == 'User.'
        assert driver.current_url == LOGIN_URL

    def test_logout_user(self, driver, wait, registered_user):

        driver.get(BASE_URL)
        wait.until(ec.element_to_be_clickable(locators.LOGIN_BUTTON)).click()
        wait.until(ec.visibility_of_element_located(locators.EMAIL)).send_keys(registered_user["email"])
        driver.find_element(*locators.PASSWORD).send_keys(registered_user["password"])
        driver.find_element(*locators.SUBMIT_LOGIN_BUTTON).click()
        wait.until(ec.element_to_be_clickable(locators.LOGOUT_BUTTON)).click()
        assert wait.until(ec.invisibility_of_element_located(locators.PROFILE_AVATAR))
        assert wait.until(ec.invisibility_of_element_located(locators.PROFILE_NAME))
        assert driver.find_element(*locators.LOGIN_BUTTON).is_displayed()