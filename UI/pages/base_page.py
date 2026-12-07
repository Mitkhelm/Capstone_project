import allure
from playwright.sync_api import Page, Locator


class BasePage:

    @allure.step("Инициализирует базовую страницу")
    def __init__(self, page: Page):
        """
        Конструктор базового класса BasePage.
        Сохраняет экземпляр страницы Playwright для работы в дочерних Page Object.
        :param page: Page - объект активной вкладки браузера Playwright.
        :return: None
        """
        with allure.step("Сохраняет объект страницы браузера"):
            self.page = page

    @allure.step("Ожидает видимости элемента на странице (таймаут {timeout} мс)")
    def wait_for_element(self, locator: Locator, timeout: int = 10000):
        """
        Ожидает, пока переданный локатор станет видимым на странице.
        :param locator: Locator - локатор целевого элемента Playwright.
        :param timeout: int - максимальное время ожидания в миллисекундах (по умолчанию 10000).
        :return: None
        """
        with allure.step("Проверяет отображение элемента в DOM"):
            locator.wait_for(state="visible", timeout=timeout)
