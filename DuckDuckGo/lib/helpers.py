import logging
import os

import allure
from selenium.common.exceptions import NoAlertPresentException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions


class Helper():

    def __init__(self, driver, test_logger):
        self.driver = driver
        self.test_logger = test_logger

    def _error_with_screenshot(self, message):
        logging.error(message)
        os.makedirs(self.test_logger.screenshot_dir, exist_ok=True)
        self.driver.save_screenshot(f"{self.test_logger.screenshot_dir}/{self.test_logger.test_name}.png")
        allure.attach(
            self.driver.get_screenshot_as_png(),
            name=f"{self.test_logger.test_name}_failure",
            attachment_type=allure.attachment_type.PNG,
        )

    def go_to_page(self, url):
        try:
            self.test_logger.info(f'Opening page: {url}')
            self.driver.get(url)
        except Exception as e:
            self._error_with_screenshot(f'Go to page failed: {e}')
            raise

    def find_and_click(self, loc, timeout=10):
        try:
            elem = WebDriverWait(self.driver, timeout).until(
                expected_conditions.element_to_be_clickable(loc)
            )
            elem.click()
            self.test_logger.info(f'Clicked element: {loc}')
        except Exception as e:
            self._error_with_screenshot(f'Find and click failed for {loc}: {e}')
            raise

    def find_and_send_keys(self, loc, inp_text, timeout=10):
        try:
            elem = WebDriverWait(self.driver, timeout).until(
                expected_conditions.visibility_of_element_located(loc)
            )
            elem.clear()
            elem.send_keys(inp_text)
            self.test_logger.info(f'Entered text into element: {loc}')
        except Exception as e:
            self._error_with_screenshot(f'Find and send keys failed for {loc}: {e}')
            raise

    def get_text(self, loc, timeout=10):
        try:
            elem = WebDriverWait(self.driver, timeout).until(
                expected_conditions.visibility_of_element_located(loc)
            )
            text = elem.text
            self.test_logger.info(f'Got text for element {loc}')
            return text
        except Exception as e:
            self._error_with_screenshot(f'Get text failed for {loc}: {e}')
            raise

    def get_all_texts(self, loc, timeout=10):
        try:
            elems = WebDriverWait(self.driver, timeout).until(
                expected_conditions.visibility_of_all_elements_located(loc)
            )
            texts = [elem.text for elem in elems]
            self.test_logger.info(f'Got {len(texts)} texts for element {loc}')
            return texts
        except Exception as e:
            self._error_with_screenshot(f'Get all texts failed for {loc}: {e}')
            raise

    def get_attribute(self, loc, attribute, timeout=10):
        try:
            elem = WebDriverWait(self.driver, timeout).until(
                expected_conditions.presence_of_element_located(loc)
            )
            value = elem.get_attribute(attribute)
            self.test_logger.info(f'Got attribute {attribute} for element {loc}: {value}')
            return value
        except Exception as e:
            self._error_with_screenshot(f'Get attribute failed for {loc}: {e}')
            raise

    def is_displayed(self, loc, timeout=10):
        try:
            elem = WebDriverWait(self.driver, timeout).until(
                expected_conditions.visibility_of_element_located(loc)
            )
            displayed = elem.is_displayed()
            self.test_logger.info(f'Element {loc} is displayed: {displayed}')
            return displayed
        except Exception as e:
            self._error_with_screenshot(f'Is displayed check failed for {loc}: {e}')
            raise

    def wait_for_url(self, url_part, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(
                expected_conditions.url_contains(url_part)
            )
            self.test_logger.info(f'URL contains: {url_part}')
        except Exception as e:
            self._error_with_screenshot(f'Wait for URL failed for {url_part}: {e}')
            raise

    def get_title(self):
        title = self.driver.title
        self.test_logger.info(f'Page title is - {title}')
        return title

    def get_current_url(self):
        url = self.driver.current_url
        self.test_logger.info(f'Current URL is - {url}')
        return url

    def is_alert_present(self):
        try:
            self.driver.switch_to.alert
            self.test_logger.warning('JavaScript alert is present')
            return True
        except NoAlertPresentException:
            self.test_logger.info('No JavaScript alert')
            return False
