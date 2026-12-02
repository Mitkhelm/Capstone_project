import re
import requests


class SearchAPI:
    def __init__(self, session: requests.Session, base_url: str):
        self.session = session
        self.endpoint = f"{base_url}/eats/v1/full-text-search/v1/search"

    def search(self, query: str) -> requests.Response:
        payload = {"text": query, "location": {"latitude": 55.7558, "longitude": 37.6173}}
        return self.session.post(self.endpoint, json=payload)

    @staticmethod
    def get_found_count(data: dict) -> int:
        header = data.get("header", {}).get("text", "")
        if header.startswith(("Найдено", "Найден")):
            match = re.search(r"\d+", header)
            return int(match.group()) if match else 0
        return 0

    @staticmethod
    def has_filters_block(data: dict) -> bool:
        return any(block.get("type") == "filters" for block in data.get("blocks", []))
