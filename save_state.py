from playwright.sync_api import sync_playwright


def save_browser_state():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            args=["--disable-blink-features=AutomationControlled"],
        )
        context = browser.new_context(
            viewport={"width": 1920, "height": 1080},
            locale="ru-RU",
        )
        page = context.new_page()
        page.goto("https://market-delivery.yandex.ru")

        print("\n" + "=" * 60)
        print("1. Если появилась капча — пройдите её в открытом окне браузера.")
        print("2. Укажите адрес доставки (например: Москва, Тверская, 1).")
        print("3. (Опционально) Авторизуйтесь в Яндекс ID для максимального доверия.")
        print("=" * 60)
        input("\nПосле выполнения этих шагов нажмите ENTER здесь в консоли...")

        context.storage_state(path="state.json")
        print("Состояние успешно сохранено в state.json!")
        browser.close()


if __name__ == "__main__":
    save_browser_state()
