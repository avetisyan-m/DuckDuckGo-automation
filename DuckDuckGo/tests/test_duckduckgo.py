import time

import pytest

import config
from pages.home_page import HomePage
from pages.results_page import ResultsPage
from testdata import test_data


@pytest.mark.positive
def test_home_page_opens(get_driver, test_logger):
    driver = get_driver

    home_page_obj = HomePage(driver, test_logger)

    home_page_obj.open_home_page()
    assert 'DuckDuckGo' in home_page_obj.get_title()
    assert home_page_obj.is_search_input_displayed()


@pytest.mark.positive
@pytest.mark.parametrize('query', test_data.search_queries)
def test_search_returns_results(get_driver, test_logger, query):
    driver = get_driver

    # Create objects
    home_page_obj = HomePage(driver, test_logger)
    results_page_obj = ResultsPage(driver, test_logger)

    home_page_obj.open_home_page()
    home_page_obj.search(query)

    assert query in results_page_obj.get_title()
    assert results_page_obj.get_search_value() == query
    titles = results_page_obj.get_result_titles()
    assert len(titles) > 0
    assert any(query.lower() in title.lower() for title in titles)


@pytest.mark.positive
def test_search_is_case_insensitive(get_driver, test_logger):
    driver = get_driver

    # Create objects
    home_page_obj = HomePage(driver, test_logger)
    results_page_obj = ResultsPage(driver, test_logger)

    home_page_obj.open_home_page()
    home_page_obj.search(test_data.mixed_case_query)

    titles = results_page_obj.get_result_titles()
    assert any('selenium' in title.lower() for title in titles)


@pytest.mark.positive
def test_search_with_non_latin_text(get_driver, test_logger):
    driver = get_driver

    # Create objects
    home_page_obj = HomePage(driver, test_logger)
    results_page_obj = ResultsPage(driver, test_logger)

    home_page_obj.open_home_page()
    home_page_obj.search(test_data.non_latin_query)

    assert results_page_obj.get_search_value() == test_data.non_latin_query
    assert len(results_page_obj.get_result_titles()) > 0


@pytest.mark.positive
def test_long_query_within_limit_works(get_driver, test_logger):
    driver = get_driver

    # Create objects
    home_page_obj = HomePage(driver, test_logger)
    results_page_obj = ResultsPage(driver, test_logger)

    home_page_obj.open_home_page()
    home_page_obj.search(test_data.long_query)

    assert '50x' not in results_page_obj.get_current_url()
    assert results_page_obj.get_search_value() == test_data.long_query


@pytest.mark.negative
@pytest.mark.parametrize('query', test_data.empty_queries, ids=['empty', 'only_spaces'])
def test_empty_search_stays_on_home_page(get_driver, test_logger, query):
    driver = get_driver

    # Create objects
    home_page_obj = HomePage(driver, test_logger)

    home_page_obj.open_home_page()
    home_page_obj.submit_search(query)
    time.sleep(2)

    assert home_page_obj.get_current_url() == config.duckduckgo_url
    assert home_page_obj.is_search_input_displayed()


@pytest.mark.negative
def test_special_characters_search(get_driver, test_logger):
    driver = get_driver

    # Create objects
    home_page_obj = HomePage(driver, test_logger)

    home_page_obj.open_home_page()
    home_page_obj.submit_search(test_data.special_characters_query)
    time.sleep(2)

    assert home_page_obj.get_current_url() == config.duckduckgo_url
    assert not home_page_obj.is_alert_present()
    assert home_page_obj.get_search_value() == test_data.special_characters_query


@pytest.mark.negative
def test_too_long_query_shows_error(get_driver, test_logger):
    driver = get_driver

    # Create objects
    home_page_obj = HomePage(driver, test_logger)

    home_page_obj.open_home_page()
    home_page_obj.submit_search(test_data.too_long_query)
    home_page_obj.wait_for_url('50x.html')

    assert 'too long' in home_page_obj.get_page_text()
