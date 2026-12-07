import os
import pytest
import requests
from dotenv import load_dotenv
from API.pages.search_api import SearchAPI
from API.pages.menu_api import MenuAPI

# Загружаем переменные окружения из файла .env
load_dotenv()

BASE_URL = "https://market-delivery.yandex.ru"
API_KEY = os.getenv("API_KEY")


@pytest.fixture
def session():
    if not API_KEY:
        pytest.fail("Не задан API_KEY. Создайте файл .env на основе .env.example и укажите ключ.")
    with requests.Session() as s:
        s.headers.update({
            "Content-Type": "application/json",
            "X-Api-Key": API_KEY,
        })
        yield s


@pytest.fixture
def search_api(session):
    return SearchAPI(session, BASE_URL)


@pytest.fixture
def menu_api(session):
    return MenuAPI(session, BASE_URL)


@pytest.fixture(scope="function")
def api_client():
    """
    Создает изолированную HTTP-сессию для каждого отдельного теста,
    гарантируя их полную независимость.
    """
    with requests.Session() as session:
        session.headers.update({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        })
        yield session


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL
