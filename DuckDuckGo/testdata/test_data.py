search_queries = ['Selenium', 'Python', 'PyTest']
mixed_case_query = 'sElEnIuM'
non_latin_query = 'Հայաստան'
long_query = 'a' * 200  # long, but below DuckDuckGo's limit
too_long_query = 'a' * 1000  # DuckDuckGo shows an error page
empty_queries = ['', '     ']
special_characters_query = '!%$#*&()^%$#@@'
