import allure
import pytest
import requests
from API.pages.search_api import SearchAPI


@allure.suite("API тесты Маркет Деливери")
@allure.feature("Полнотекстовый поиск")
@allure.story("Позитивный поиск товара по названию")
@allure.title("Успешный поиск товара по запросу '{query}'")
@allure.description(
    "Отправляет POST-запрос поиска с валидным названием товара '{query}', "
    "проверяет статус ответа 200, ненулевое количество найденных позиций и наличие блока фильтров."
)
@allure.severity("CRITICAL")
@pytest.mark.parametrize("query", ["чизбургер"])
def test_search_success(search_api: SearchAPI, query: str) -> None:
    with allure.step(f"Выполняет поисковый запрос '{query}'"):
        res: requests.Response = search_api.search(query)

    with allure.step("Проверяет, что сервер вернул статус-код 200"):
        assert res.status_code == 200, f"Ожидался статус 200, но получен {res.status_code}"

    with allure.step("Парсит JSON-ответ и проверяет количество найденных позиций (> 0)"):
        data: dict[str, object] = res.json()
        assert search_api.get_found_count(data) > 0, f"По запросу '{query}' не найдено ни одной позиции"

    with allure.step("Проверяет наличие блока фильтров в ответе"):
        assert search_api.has_filters_block(data), "В ответе поиска отсутствует блок фильтров"


@allure.suite("API тесты Маркет Деливери")
@allure.feature("Полнотекстовый поиск")
@allure.story("Негативный поиск: пустой запрос")
@allure.title("Проверка поведения поиска при пустом запросе ('{query}')")
@allure.description(
    "Отправляет POST-запрос поиска с пустой строкой, проверяет корректный статус ответа (200 или 400) "
    "и отсутствие найденных позиций при статусе 200."
)
@allure.severity("NORMAL")
@pytest.mark.parametrize("query", [""])
def test_search_empty_query(search_api: SearchAPI, query: str) -> None:
    with allure.step("Выполняет поисковый запрос с пустой строкой"):
        res: requests.Response = search_api.search(query)

    with allure.step("Проверяет, что сервер вернул корректный статус-код (200 или 400)"):
        assert res.status_code in (200, 400), f"Ожидался статус 200 или 400, но получен {res.status_code}"

    if res.status_code == 200:
        with allure.step("Проверяет, что при статусе 200 количество найденных позиций равно 0"):
            assert search_api.get_found_count(res.json()) == 0, "Для пустого запроса вернулись результаты поиска"


@allure.suite("API тесты Маркет Деливери")
@allure.feature("Полнотекстовый поиск")
@allure.story("Негативный поиск: несуществующий товар")
@allure.title("Поиск по несуществующему запросу '{query}'")
@allure.description(
    "Отправляет POST-запрос поиска с заведомо несуществующим названием товара '{query}', "
    "проверяет статус ответа 200 и нулевой счетчик найденных позиций."
)
@allure.severity("NORMAL")
@pytest.mark.parametrize("query", ["несуществующий_товар_99999"])
def test_search_not_found(search_api: SearchAPI, query: str) -> None:
    with allure.step(f"Выполняет поисковый запрос '{query}'"):
        res: requests.Response = search_api.search(query)

    with allure.step("Проверяет, что сервер вернул статус-код 200"):
        assert res.status_code == 200, f"Ожидался статус 200, но получен {res.status_code}"

    with allure.step("Проверяет, что количество найденных позиций равно 0"):
        assert search_api.get_found_count(res.json()) == 0, f"Для запроса '{query}' неожиданно нашлись товары"
