import requests


class MenuAPI:
    def __init__(self, session: requests.Session, base_url: str):
        self.session = session
        self.base_url = base_url

    def get_menu(self, place_slug: str) -> requests.Response:
        url = f"{self.base_url}/api/v2/menu/retrieve/{place_slug}"
        params = {"latitude": 55.7558, "longitude": 37.6173, "shippingType": "delivery"}
        return self.session.get(url, params=params)

    @staticmethod
    def find_item_by_name(data: dict, name: str) -> dict | None:
        categories = data.get("payload", {}).get("categories", [])
        return next(
            (item for cat in categories for item in cat.get("items", []) if item.get("name", "").lower() == name.lower()),
            None
        )
