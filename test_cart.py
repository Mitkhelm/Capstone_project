import pytest


@pytest.mark.parametrize("place_slug, item_id, quantity", [("burger_king_ghdor", 2037583774, 1)])
def test_add_cheeseburger_to_cart(cart_api, place_slug, item_id, quantity):
    res = cart_api.add_item(place_slug, item_id, quantity)
    assert res.status_code == 200, f"Ошибка {res.status_code}: {res.text}"

    data = res.json()
    assert data.get("cart", {}).get("place_slug") == place_slug
    assert any(i.get("item_id") == item_id and i.get("quantity") == quantity for i in cart_api.get_items(data))
