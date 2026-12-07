import allure


@allure.suite("API тесты Маркет Деливери")
@allure.feature("Доступность страниц ритейла")
@allure.story("Открытие страницы магазина 'Пятёрочка'")
@allure.title("Проверка доступности страницы магазина 'Пятёрочка' (/retail/paterocka)")
@allure.description(
    "Отправляет GET-запрос на страницу ритейла 'Пятёрочка', проверяет HTTP-статус 200, "
    "отсутствие редиректа на страницу авторизации Яндекс Паспорта и непустое тело ответа."
)
@allure.severity("CRITICAL")
def test_open_paterocka_page(api_client, base_url):
    """
    Тест проверяет доступность публичной страницы магазина 'Пятёрочка' без авторизации.
    :param api_client: requests.Session - изолированная HTTP-сессия.
    :param base_url: str - базовый URL тестируемого сервиса.
    :return: None
    """
    with allure.step("Формирует URL страницы магазина 'Пятёрочка'"):
        endpoint = "/retail/paterocka"
        url = f"{base_url}{endpoint}"

    with allure.step(f"Отправляет GET-запрос на {url}"):
        response = api_client.get(url, allow_redirects=True)

    with allure.step("Проверяет, что сервер вернул статус-код 200"):
        assert response.status_code == 200, (
            f"Ожидался статус 200, но получен {response.status_code} для URL: {response.url}"
        )

    with allure.step("Проверяет отсутствие редиректа на страницу авторизации passport.yandex.ru"):
        assert "passport.yandex.ru" not in response.url, "Произошел редирект на авторизацию"

    with allure.step("Проверяет, что тело ответа не пустое"):
        assert len(response.text) > 0, "Тело ответа пустое"
