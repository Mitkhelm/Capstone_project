import re
import allure
import pytest
from playwright.sync_api import expect
from UI.pages.main_page import MainPage
from UI.pages.restaurant_page import RestaurantPage


@allure.suite("UI тесты Маркет Деливери")
@allure.feature("Поиск и каталог ресторанов")
class TestMarketDeliveryUI:

    @allure.story("Поиск товаров")
    @allure.title("Позитивный поиск товара 'чизбургер'")
    @allure.description(
        "Вводит запрос 'чизбургер' в строку поиска на главной странице, проверяет изменение URL, "
        "отображение карточек результатов и наличие текста 'Чизбургер' в выдаче."
    )
    @allure.severity("CRITICAL")
    def test_search_cheeseburger_positive(self, page):
        """
        Тест проверяет успешный поиск существующего товара 'чизбургер' через UI.
        :param page: Page - объект активной вкладки браузера Playwright.
        :return: None
        """
        main_page = MainPage(page)
        main_page.search_for("чизбургер")

        with allure.step("Проверяет, что URL обновился и содержит параметры поиска"):
            expect(page).to_have_url(re.compile(r".*(search|query).*"), timeout=10000)

        with allure.step("Проверяет отображение карточек результатов и наличие текста 'Чизбургер'"):
            expect(main_page.search_results_items.first).to_be_visible(timeout=10000)
            expect(page.locator("body")).to_contain_text("Чизбургер", ignore_case=True)

    @allure.story("Поиск товаров")
    @allure.title("Негативный поиск по несуществующему запросу")
    @allure.description(
        "Вводит заведомо несуществующую комбинацию символов в строку поиска "
        "и проверяет отображение заглушки 'Ничего не нашли'."
    )
    @allure.severity("NORMAL")
    def test_search_non_existent_item_negative(self, page):
        """
        Тест проверяет отображение заглушки при поиске несуществующего товара.
        :param page: Page - объект активной вкладки браузера Playwright.
        :return: None
        """
        main_page = MainPage(page)
        main_page.search_for("абракадабра12345xyz")

        with allure.step("Проверяет отображение сообщения об отсутствии результатов поиска"):
            expect(main_page.empty_search_message).to_be_visible(timeout=10000)

    @allure.story("Поиск товаров")
    @allure.title("Негативный поиск только из спецсимволов")
    @allure.description(
        "Вводит в строку поиска только спецсимволы ('@@@###$$$%%%'), проверяет передачу параметра в URL, "
        "сохранение доступности строки поиска и отсутствие карточек товаров в выдаче."
    )
    @allure.severity("MINOR")
    def test_search_special_characters_negative(self, page):
        """
        Тест проверяет корректную обработку поиска при вводе только специальных символов.
        :param page: Page - объект активной вкладки браузера Playwright.
        :return: None
        """
        main_page = MainPage(page)
        main_page.search_for("@@@###$$$%%%")

        with allure.step("Проверяет передачу поискового запроса в URL и доступность строки поиска"):
            expect(page).to_have_url(re.compile(r".*(query|search)=.*", re.IGNORECASE), timeout=10000)
            expect(main_page.search_input).to_be_visible(timeout=10000)

        with allure.step("Проверяет, что по запросу из спецсимволов не отображаются карточки товаров"):
            expect(main_page.search_results_items).to_have_count(0)

    @allure.story("Страница ресторана")
    @allure.title("Переход по ссылке ресторана 'Бургер Кинг'")
    @allure.description(
        "Находит ресторан 'Бургер Кинг' через поиск, переходит по ссылке ресторана "
        "и проверяет URL и заголовок открывшейся страницы."
    )
    @allure.severity("CRITICAL")
    def test_navigate_to_burger_king(self, page):
        """
        Тест проверяет поиск и переход на страницу ресторана 'Бургер Кинг'.
        :param page: Page - объект активной вкладки браузера Playwright.
        :return: None
        """
        main_page = MainPage(page)
        restaurant_page = RestaurantPage(page)

        main_page.open_burger_king()

        with allure.step("Проверяет переход на URL ресторана 'Бургер Кинг' и отображение его заголовка"):
            expect(page).to_have_url(re.compile(r".*/r/.*burger[-_]?king.*", re.IGNORECASE), timeout=10000)
            expect(restaurant_page.restaurant_title).to_contain_text("Бургер Кинг", ignore_case=True, timeout=10000)

    @allure.story("Карточка товара")
    @allure.title("Просмотр карточки товара 'Чизбургер' в ресторане 'Бургер Кинг'")
    @allure.description(
        "Открывает страницу ресторана 'Бургер Кинг', находит в меню позицию 'Чизбургер', "
        "открывает её карточку и проверяет наличие кнопки закрытия, названия, цены и кнопки добавления в корзину."
    )
    @allure.severity("CRITICAL")
    def test_view_cheeseburger_card_in_burger_king(self, page):
        """
        Тест проверяет открытие и содержимое карточки товара 'Чизбургер' в меню 'Бургер Кинг'.
        :param page: Page - объект активной вкладки браузера Playwright.
        :return: None
        """
        main_page = MainPage(page)
        restaurant_page = RestaurantPage(page)

        main_page.open_burger_king()

        with allure.step("Проверяет, что открылась страница ресторана 'Бургер Кинг'"):
            expect(page).to_have_url(re.compile(r".*/r/.*burger[-_]?king.*", re.IGNORECASE), timeout=10000)
            expect(restaurant_page.restaurant_title).to_contain_text("Бургер Кинг", ignore_case=True, timeout=10000)

        restaurant_page.find_and_open_product("Чизбургер")

        with allure.step("Проверяет элементы открытой карточки товара: кнопка закрытия, название, цена, кнопка добавления"):
            expect(restaurant_page.product_close_or_back_btn).to_be_visible(timeout=10000)
            expect(restaurant_page.modal_title).to_be_visible()
            expect(restaurant_page.modal_price).to_be_visible()
            expect(restaurant_page.add_to_cart_btn).to_be_visible()
