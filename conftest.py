import pytest
import requests
from API.pages.search_api import SearchAPI
from API.pages.menu_api import MenuAPI

BASE_URL = "https://market-delivery.yandex.ru"
API_KEY = "y0__wgBEMG-liYYv99QIPnB4-0ZMNG8yJYIGCR9nwTj_t0iTeenBctbBA_Nxi4"

@pytest.fixture
def session():
    with requests.Session() as s:
        s.headers.update({"Content-Type": "application/json", "X-Api-Key": API_KEY})
        yield s


@pytest.fixture
def search_api(session):
    return SearchAPI(session, BASE_URL)


@pytest.fixture
def menu_api(session):
    return MenuAPI(session, BASE_URL)
