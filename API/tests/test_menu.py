import allure
import pytest
import requests
from API.pages.menu_api import MenuAPI


@allure.suite("API тесты Маркет Деливери")
@allure.feature("Меню ресторанов")
@allure.story("Получение карточки товара из меню ресторана")
@allure.title("Проверка карточки товара '{item_name}' в меню ресторана '{place_slug}'")
@allure.description(
    "Запрашивает меню ресторана через API, находит позицию '{item_name}' и проверяет "
    "статус ответа 200, наличие товара в продаже, корректную цену (> 0) и заполненное описание."
)
@allure.severity("CRITICAL")
@pytest.mark.parametrize("place_slug, item_name", [("burger_king_cubjy", "Чизбургер")])
def test_view_cheeseburger_card(menu_api: MenuAPI, place_slug: str, item_name: str) -> None:
    with allure.step(f"Отправляет запрос на получение меню ресторана '{place_slug}'"):
        res: requests.Response = menu_api.get_menu(place_slug)

    with allure.step("Проверяет, что сервер вернул статус-код 200"):
        assert res.status_code == 200, f"Ожидался статус 200, но получен {res.status_code}"

    with allure.step(f"Ищет позицию '{item_name}' в полученном меню"):
        item: dict[str, object] | None = menu_api.find_item_by_name(res.json(), item_name)
        assert item is not None, f"Товар '{item_name}' не найден в меню '{place_slug}'"

    with allure.step("Проверяет доступность товара для заказа (available == True)"):
        assert item["available"] is True, f"Товар '{item_name}' недоступен для заказа"

    with allure.step("Проверяет, что цена товара больше 0"):
        price = item.get("price")
        assert isinstance(price, (int, float)) and price > 0, f"Некорректная цена товара: {price}"

    with allure.step("Проверяет наличие описания у карточки товара"):
        assert item.get("description"), f"У товара '{item_name}' отсутствует описание"
