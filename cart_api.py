import uuid
import requests


class CartAPI:
    def __init__(self, session: requests.Session, base_url: str):
        self.session = session
        self.base_url = base_url
        self.endpoint = f"{base_url}/api/v1/cart"
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:161.0) Gecko/20100101 Firefox/161.0",
            "Accept": "application/json, text/plain, */*",
            "Accept-Language": "ru",
            "X-Platform": "dc_desktop_web",
            "X-App-Version": "26.50.11",
            "X-Device-Id": str(uuid.uuid4()),
            "X-Client-Session": str(uuid.uuid4()),
            "Origin": base_url
        })

    def add_item(
        self,
        place_slug: str,
        item_id: int,
        quantity: int = 1,
        latitude: float = 55.7228,
        longitude: float = 37.46019
    ) -> requests.Response:
        self.session.headers["X-Ya-Coordinates"] = f"latitude={latitude},longitude={longitude}"

        params = {
            "soft_multi": "true",
            "longitude": longitude,
            "latitude": latitude,
            "screen": "menu",
            "shippingType": "delivery",
            "autoTranslate": "false",
            "plus_subscription_toggle_state": "false",
            "combo_subscription_toggle_state": "false",
            "is_delivery_without_address": "false"
        }
        payload = {
            "quantity": quantity,
            "place_slug": place_slug,
            "place_business": "restaurant",
            "item_options": [],
            "item_id": item_id
        }
        return self.session.post(self.endpoint, params=params, json=payload)

    @staticmethod
    def get_items(data: dict) -> list:
        return data.get("cart", {}).get("items", [])

    @staticmethod
    def get_place_slug(data: dict) -> str:
        return data.get("cart", {}).get("place_slug", "")
