import pytest
from selene.support.shared import browser
from selene import be, have, query
import time


def test_search_with_results(setup_browser):
    search_field = browser.element('[name="q"]')
    search_field.should(be.visible).type('Python автоматизация тестирования qa.guru').press_enter()

    browser.element('[data-testid="result"]').should(be.visible)

    results = browser.all('[data-testid="result"]')
    results.should(have.size_greater_than_or_equal(5))

    all_links = browser.all('a')
    qa_guru_links = []

    for element in list(all_links)[:10]:
        href = element.get(query.attribute('href'))
        if href and 'qa.guru' in href:
            qa_guru_links.append(href)

    print(f'Найдено ссылок на qa.guru: {len(qa_guru_links)}')
    assert len(qa_guru_links) > 0, "Не найдено ссылок на qa.guru"



def test_search_without_results(setup_browser, random_query):
    print('\n Тест на поиск БЕЗ результатов')

    search_field = browser.element('[name="q"]')
    search_field.should(be.visible).type(random_query).press_enter()

    time.sleep(2)

    no_results_found = False

    possible_selectors = [
        '.message--no-results',
        '.no-results',
        '[data-testid="no-results-msg"]',
        '.zero-results',
        'div:contains("No results")',
        'div:contains("ничего не найдено")'
    ]

    for selector in possible_selectors:
        try:
            element = browser.element(selector)
            if element.matching(be.visible):
                print(f' Найдено сообщение об отсутствии результатов')
                no_results_found = True
                break
        except:
            continue

    if not no_results_found:
        print(' Специальное сообщение не найдено, проверяем результаты...')

        results = browser.all('[data-testid="result"]')

        if results.matching(have.size_greater_than(0)):
            print(f' Найдено {len(results)} результатов')

            first_result = results.first
            result_text = first_result.get(query.text or '')

            if random_query.lower() in result_text.lower():
                print(f' Найден релевантный результат!')
                print(f' Зайпрос: {random_query}')
                print(f'Результат содержит: {result_text[:100]}...')

                assert False, 'Найден релевантный    результат для случайного запроса'
            else:
                print(f'Результаты найдены, но они не релеватны (ожидаемо)')
        else:
            print(f'Результатов не найдено (ожидаемо)')
    print('Тест на поиск без результатов завершен')

def test_different_browser_sizes(setup_browser):
    window_size = browser.driver.get_window_size()

    assert window_size['width'] >= 1280, \
        f'Ширина должна быть 1280, а не {window_size["width"]}'
    
    assert window_size['height'] >= 720, \
        f'Высота должна быть 720, а не {window_size["height"]}'
    
    print(f'✓ Размер браузера корректен: {window_size["width"]}x{window_size["height"]}')