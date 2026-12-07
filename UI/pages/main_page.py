import allure
from playwright.sync_api import Page
from .base_page import BasePage


class MainPage(BasePage):

    @allure.step("Инициализирует главную страницу Маркет Деливери")
    def __init__(self, page: Page):
        """
        Конструктор класса MainPage.
        Инициализирует локаторы поля поиска, результатов выдачи, заглушки пустого поиска и ссылки на 'Бургер Кинг'.
        :param page: Page - объект активной вкладки браузера Playwright.
        :return: None
        """
        super().__init__(page)

        with allure.step("Определяет локатор поля поиска"):
            self.search_input = page.locator(
                "input[placeholder*='Найти'], input[placeholder*='Поиск'], input[type='search']"
            ).first

        with allure.step("Определяет локатор карточек в результатах поиска"):
            self.search_results_items = page.locator("[data-testid*='product'], [data-testid*='place'], article")

        with allure.step("Определяет локатор сообщения об отсутствии результатов"):
            self.empty_search_message = page.get_by_text("Ничего не нашли", exact=False).or_(
                page.get_by_text("По вашему запросу ничего", exact=False)
            )

        with allure.step("Определяет локатор ссылки на ресторан 'Бургер Кинг'"):
            self.burger_king_link = page.locator("a").filter(has_text="Бургер Кинг").first

    @allure.step("Выполняет поиск по запросу '{query}'")
    def search_for(self, query: str):
        """
        Ожидает поле поиска, вводит переданный поисковый запрос и подтверждает его нажатием Enter.
        :param query: str - текст поискового запроса.
        :return: None
        """
        with allure.step("Ожидает отображения поля поиска"):
            self.wait_for_element(self.search_input)

        with allure.step(f"Вводит текст '{query}' в поле поиска"):
            self.search_input.click()
            self.search_input.fill(query)

        with allure.step("Нажимает клавишу Enter для запуска поиска"):
            self.search_input.press("Enter")

    @allure.step("Находит и переходит на страницу ресторана 'Бургер Кинг'")
    def open_burger_king(self):
        """
        Выполняет поиск ресторана 'Бургер Кинг', дожидается выдачи и открывает страницу ресторана в текущей вкладке.
        :return: None
        """
        with allure.step("Выполняет поиск по названию 'Бургер Кинг'"):
            self.search_for("Бургер Кинг")

        with allure.step("Ожидает отображения результатов поиска и ссылки на 'Бургер Кинг'"):
            self.wait_for_element(self.search_results_items.first)
            self.wait_for_element(self.burger_king_link)

        with allure.step("Переходит по ссылке ресторана 'Бургер Кинг' в текущей вкладке"):
            self.burger_king_link.evaluate("el => el.removeAttribute('target')")
            self.burger_king_link.click()
