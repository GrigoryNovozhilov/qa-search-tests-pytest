import pytest
from selene.support.shared import browser

@pytest.fixture(scope='function')
def setup_browser():
    print(f'\n Открываем браузер (выполняется ДО теста)')

    browser.config.timeout = 10
    browser.config.window_width = 1280
    browser.config.window_height = 720

    print(f' Размер окна: {browser.config.window_width}x{browser.config.window_height}')

    browser.open('https://duckduckgo.com')

    yield browser

    print('\n Закрываем браузер (выполняется ПОСЛЕ теста)')
    browser.quit()

@pytest.fixture
def random_query():
    import random
    import string

    chars = string.ascii_letters + string.digits + '!@#$%^&*()_+-=[]{}|;:,.<>?'

    return ''.join(random.choices(chars, k=25))