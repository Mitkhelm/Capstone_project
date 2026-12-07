import os
import allure
import pytest
from playwright.sync_api import Page, Browser, BrowserContext, Error as PlaywrightError, expect
from conftest import BASE_URL

STATE_FILE = os.path.join(os.path.dirname(__file__), "browser_state.json")


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {
        **browser_type_launch_args,
        "args": ["--disable-blink-features=AutomationControlled"],
    }


@pytest.fixture(scope="function")
def context(browser: Browser) -> BrowserContext:
    context_kwargs = {
        "base_url": BASE_URL,
        "viewport": {"width": 1440, "height": 900},
        "locale": "ru-RU",
        "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    }
    if os.path.exists(STATE_FILE):
        context_kwargs["storage_state"] = STATE_FILE

    ctx = browser.new_context(**context_kwargs)
    yield ctx
    ctx.close()


@pytest.fixture(scope="function")
def page(context: BrowserContext) -> Page:
    page = context.new_page()
    page.route("**/mc.yandex.ru/**", lambda route: route.abort())

    for attempt in range(3):
        try:
            page.goto("/", wait_until="load", timeout=15000)
            break
        except PlaywrightError as e:
            err_msg = str(e)
            if "showcaptcha" in err_msg or "interrupted" in err_msg:
                break
            if "ERR_CONNECTION_RESET" in err_msg and attempt < 2:
                continue
            raise

    # Перехват SmartCaptcha сразу после загрузки страницы
    if "showcaptcha" in page.url or page.get_by_text("Вы не робот").is_visible():
        page.pause()
        page.wait_for_url(lambda url: "showcaptcha" not in url, timeout=60000)

    specify_address_btn = page.get_by_role("button", name="Укажите адрес")
    if specify_address_btn.is_visible():
        specify_address_btn.click()

        address_input = page.get_by_role("textbox", name="Введите улицу и дом")
        address_input.wait_for(state="visible", timeout=5000)
        address_input.click()
        address_input.press_sequentially("Москва, Тверская, 7", delay=60)

        suggestion = page.locator("[role='listbox'] [role='option'], [role='listbox'] li").filter(has_text="7").first
        suggestion.wait_for(state="visible", timeout=7000)
        suggestion.click()

        ok_btn = page.get_by_role("button", name="Ок", exact=True)
        if address_input.is_visible():
            expect(ok_btn).to_be_enabled(timeout=5000)
            ok_btn.click()

        address_input.wait_for(state="hidden", timeout=5000)

    # Сохраняем свежие куки (пройденную капчу и адрес)
    context.storage_state(path=STATE_FILE)

    return page


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Прикрепляет скриншот страницы в Allure-отчет при падении UI-теста."""
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        page = item.funcargs.get("page")
        if page:
            screenshot = page.screenshot(full_page=True)
            allure.attach(
                screenshot,
                name="Скриншот при падении",
                attachment_type=allure.attachment_type.PNG,
            )
