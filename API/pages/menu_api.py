import allure
import requests


class MenuAPI:

    @allure.step("Инициализирует клиент API меню")
    def __init__(self, session: requests.Session, base_url: str) -> None:
        with allure.step("Сохраняет HTTP-сессию"):
            self.session: requests.Session = session

        with allure.step("Сохраняет базовый URL"):
            self.base_url: str = base_url

    @allure.step("Запрашивает меню ресторана '{place_slug}'")
    def get_menu(self, place_slug: str) -> requests.Response:
        with allure.step("Формирует URL и параметры запроса"):
            url: str = f"{self.base_url}/api/v2/menu/retrieve/{place_slug}"
            params: dict[str, str | float] = {
                "latitude": 55.7558,
                "longitude": 37.6173,
                "shippingType": "delivery",
            }

        with allure.step(f"Отправляет GET-запрос на {url}"):
            response: requests.Response = self.session.get(url, params=params)

        return response

    @staticmethod
    @allure.step("Ищет позицию '{name}' в структуре меню")
    def find_item_by_name(data: dict[str, object], name: str) -> dict[str, object] | None:
        with allure.step("Извлекает список категорий из ответа API"):
            payload = data.get("payload")
            if not isinstance(payload, dict):
                return None
            categories = payload.get("categories")
            if not isinstance(categories, list):
                return None

        with allure.step(f"Выполняет поиск товара '{name}' по категориям"):
            for cat in categories:
                if not isinstance(cat, dict):
                    continue
                items = cat.get("items")
                if not isinstance(items, list):
                    continue
                for item in items:
                    if isinstance(item, dict) and str(item.get("name", "")).lower() == name.lower():
                        return item

        return None
