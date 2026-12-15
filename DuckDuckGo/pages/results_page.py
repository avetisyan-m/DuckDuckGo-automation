import pytest
from selenium.webdriver.common.by import By
from lib.helpers import Helper


class ResultsPage(Helper):
    # locators
    inp_search = (By.NAME, "q")
    lnk_result_titles = (By.CSS_SELECTOR, "a[data-testid='result-title-a']")
    # DuckDuckGo shows this challenge instead of results when it thinks the browser is a bot
    txt_bot_challenge = (By.XPATH, "//*[contains(text(), 'bots use DuckDuckGo too')]")

    def get_search_value(self):
        try:
            return self.get_attribute(self.inp_search, 'value')
        except Exception as e:
            self.test_logger.error(f'Get search value failed: {e}')
            raise

    def is_bot_challenge_shown(self):
        return len(self.driver.find_elements(*self.txt_bot_challenge)) > 0

    def get_result_titles(self):
        try:
            titles = self.get_all_texts(self.lnk_result_titles)
            self.test_logger.info(f'First result is - {titles[0] if titles else None}')
            return titles
        except Exception as e:
            if self.is_bot_challenge_shown():
                # Not a product bug: DuckDuckGo blocked automated traffic, so results can't be checked
                self.test_logger.warning('DuckDuckGo showed a bot challenge instead of results')
                pytest.skip('DuckDuckGo showed a bot challenge (CAPTCHA) instead of search results')
            self.test_logger.error(f'Get result titles failed: {type(e).__name__} {e}')
            raise
