import re
import allure
import requests


class SearchAPI:

    @allure.step("Инициализирует клиент API поиска")
    def __init__(self, session: requests.Session, base_url: str) -> None:
        with allure.step("Сохраняет HTTP-сессию"):
            self.session: requests.Session = session

        with allure.step("Формирует URL эндпоинта поиска"):
            self.endpoint: str = f"{base_url}/eats/v1/full-text-search/v1/search"

    @allure.step("Выполняет поисковый запрос '{query}' через API")
    def search(self, query: str) -> requests.Response:
        with allure.step("Формирует тело запроса (payload)"):
            payload: dict[str, object] = {
                "text": query,
                "location": {"latitude": 55.7558, "longitude": 37.6173},
            }

        with allure.step(f"Отправляет POST-запрос на {self.endpoint}"):
            response: requests.Response = self.session.post(self.endpoint, json=payload)

        return response

    @staticmethod
    @allure.step("Извлекает количество найденных позиций из заголовка ответа")
    def get_found_count(data: dict[str, object]) -> int:
        with allure.step("Получает текст заголовка из ответа API"):
            header_obj = data.get("header")
            header: str = str(header_obj.get("text", "")) if isinstance(header_obj, dict) else ""

        with allure.step("Извлекает числовое значение из текста заголовка"):
            if header.startswith(("Найдено", "Найден")):
                match: re.Match[str] | None = re.search(r"\d+", header)
                return int(match.group()) if match else 0

        return 0

    @staticmethod
    @allure.step("Проверяет наличие блока фильтров в ответе поиска")
    def has_filters_block(data: dict[str, object]) -> bool:
        with allure.step("Проверяет наличие элемента с type == 'filters' в списке blocks"):
            blocks = data.get("blocks")
            if not isinstance(blocks, list):
                return False
            result: bool = any(isinstance(block, dict) and block.get("type") == "filters" for block in blocks)

        return result
