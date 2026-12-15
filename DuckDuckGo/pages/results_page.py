from selenium.webdriver.common.by import By
from lib.helpers import Helper


class ResultsPage(Helper):
    # locators
    inp_search = (By.NAME, "q")
    lnk_result_titles = (By.CSS_SELECTOR, "a[data-testid='result-title-a']")

    def get_search_value(self):
        try:
            return self.get_attribute(self.inp_search, 'value')
        except Exception as e:
            self.test_logger.error(f'Get search value failed: {e}')
            raise

    def get_result_titles(self):
        try:
            titles = self.get_all_texts(self.lnk_result_titles)
            self.test_logger.info(f'First result is - {titles[0] if titles else None}')
            return titles
        except Exception as e:
            self.test_logger.error(f'Get result titles failed: {e}')
            raise
