import time
from selenium.webdriver.support import expected_conditions as ec
import locators

class TestAds:

    def test_create_ad_unauthorized_user(self, driver, wait):
        driver.get("https://qa-desk.education-services.ru/")
        wait.until(ec.element_to_be_clickable(locators.CREATE_AD_MAIN_BUTTON)).click()
        assert wait.until(ec.visibility_of_element_located(locators.AUTH_PROMPT_TEXT)).text == 'Чтобы разместить объявление, авторизуйтесь'

    def test_create_ad_authorized_user(self, driver, wait, registered_user):
        driver.get("https://qa-desk.education-services.ru/")
        wait.until(ec.element_to_be_clickable(locators.LOGIN_BUTTON)).click()
        wait.until(ec.visibility_of_element_located(locators.EMAIL)).send_keys(registered_user["email"])
        driver.find_element(*locators.PASSWORD).send_keys(registered_user["password"])
        driver.find_element(*locators.SUBMIT_LOGIN_BUTTON).click()
        time.sleep(1)
        wait.until(ec.element_to_be_clickable(locators.CREATE_AD_MAIN_BUTTON)).click()
        wait.until(ec.visibility_of_element_located(locators.AD_NAME)).send_keys("Новое объявление")
        wait.until(ec.visibility_of_element_located(locators.AD_DESCRIPTION)).send_keys("Очень нужная вещь")
        driver.find_element(*locators.AD_PRICE).send_keys("700")
        driver.find_element(*locators.CATEGORY_DROPDOWN).click()
        wait.until(ec.element_to_be_clickable(locators.CATEGORY_NAME)).click()
        driver.find_element(*locators.CITY_DROPDOWN).click()
        wait.until(ec.element_to_be_clickable(locators.CITY_NAME)).click()
        driver.find_element(*locators.CONDITION_USED_CHECKBOX).click()
        driver.find_element(*locators.PUBLISH_BUTTON).click()
        time.sleep(1)
        wait.until(ec.element_to_be_clickable(locators.PROFILE_BUTTON)).click()
        time.sleep(1)
        assert driver.find_element(*locators.MY_ADS_FIRST_TITLE).text == 'Новое объявление'
