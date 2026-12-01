import pytest


@pytest.mark.parametrize("place_slug, item_name", [("burger_king_cubjy", "Чизбургер")])
def test_view_cheeseburger_card(menu_api, place_slug, item_name):
    res = menu_api.get_menu(place_slug)
    assert res.status_code == 200

    item = menu_api.find_item_by_name(res.json(), item_name)
    assert item is not None, f"Товар '{item_name}' не найден в меню '{place_slug}'"
    assert item["available"] is True
    assert item["price"] > 0
    assert item.get("description")
