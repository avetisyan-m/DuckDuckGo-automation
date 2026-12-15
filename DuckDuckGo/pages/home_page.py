from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from lib.helpers import Helper
import config


class HomePage(Helper):
    # locators
    inp_search = (By.NAME, "q")
    body = (By.TAG_NAME, "body")

    def open_home_page(self):
        try:
            self.go_to_page(config.duckduckgo_url)
            self.test_logger.info('Opened DuckDuckGo home page')
        except Exception as e:
            self.test_logger.error(f'Open home page failed: {e}')
            raise

    def is_search_input_displayed(self):
        try:
            return self.is_displayed(self.inp_search)
        except Exception as e:
            self.test_logger.error(f'Search input check failed: {e}')
            raise

    def get_search_value(self):
        try:
            return self.get_attribute(self.inp_search, 'value')
        except Exception as e:
            self.test_logger.error(f'Get search value failed: {e}')
            raise

    def submit_search(self, query):
        """Type the query and press Enter, without waiting for results."""
        try:
            self.find_and_send_keys(self.inp_search, query + Keys.ENTER)
            self.test_logger.info(f'Submitted search ({len(query)} chars)')
        except Exception as e:
            self.test_logger.error(f'Submit search failed: {e}')
            raise

    def search(self, query):
        """Search and wait until the results page is opened."""
        try:
            self.submit_search(query)
            self.wait_for_url('q=')
            self.test_logger.info('Results page is opened')
        except Exception as e:
            self.test_logger.error(f'Search failed: {e}')
            raise

    def get_page_text(self):
        try:
            return self.get_text(self.body)
        except Exception as e:
            self.test_logger.error(f'Get page text failed: {e}')
            raise
