import re
import allure
from playwright.sync_api import Page
from .base_page import BasePage


class RestaurantPage(BasePage):

    @allure.step("Инициализирует страницу ресторана")
    def __init__(self, page: Page):
        """
        Конструктор класса RestaurantPage.
        Инициализирует локаторы заголовка ресторана, внутреннего поиска по меню и элементов карточки товара.
        :param page: Page - объект активной вкладки браузера Playwright.
        :return: None
        """
        super().__init__(page)

        with allure.step("Определяет локатор заголовка ресторана"):
            self.restaurant_title = page.locator("h1").first

        with allure.step("Определяет локатор поля поиска внутри ресторана"):
            self.in_restaurant_search = page.get_by_role("textbox", name="Найти в ресторане").or_(
                page.locator("input[placeholder*='Найти в ресторане']").first
            )

        with allure.step("Определяет локаторы элементов открытой карточки товара"):
            self.product_close_or_back_btn = page.get_by_role(
                "button", name=re.compile(r"Закрыть|Назад", re.IGNORECASE)
            ).last
            self.modal_title = page.get_by_text("Чизбургер", exact=True).last
            self.modal_price = page.locator("text=/\\d+\\s*₽/").last
            self.add_to_cart_btn = page.get_by_role(
                "button", name=re.compile(r"Добавить|В корзину", re.IGNORECASE)
            ).last

    @allure.step("Находит и открывает карточку товара '{product_name}' в меню ресторана")
    def find_and_open_product(self, product_name: str):
        """
        При наличии внутреннего поиска фильтрует меню ресторана по названию блюда,
        находит кнопку открытия карточки товара и кликает по ней.
        :param product_name: str - название искомого блюда.
        :return: None
        """
        if self.in_restaurant_search.is_visible(timeout=3000):
            with allure.step(f"Вводит '{product_name}' во внутренний поиск ресторана"):
                self.in_restaurant_search.click()
                self.in_restaurant_search.fill(product_name)
                self.in_restaurant_search.press("Enter")

        with allure.step(f"Находит кнопку карточки товара '{product_name}' в меню"):
            open_card_btn = self.page.get_by_role(
                "button",
                name=re.compile(rf"^{re.escape(product_name)},\s*Цена", re.IGNORECASE),
            ).first

        with allure.step(f"Прокручивает страницу до товара '{product_name}' и открывает его карточку"):
            self.wait_for_element(open_card_btn, timeout=10000)
            open_card_btn.scroll_into_view_if_needed()
            open_card_btn.click()
