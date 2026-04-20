import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture
def driver():
    # Настройка драйвера
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")  # Запуск без окна браузера (опционально)
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.set_window_size(1920, 1080)
    yield driver
    driver.quit()


@allure.feature("Скриншотное тестирование")
@allure.story("Проверка главной страницы Wikipedia")
def test_wikipedia_screenshot(driver):
    with allure.step("Открытие главной страницы"):
        driver.get("https://www.wikipedia.org/")

    with allure.step("Поиск логотипа"):
        # Находим элемент логотипа
        logo = driver.find_element(By.CLASS_NAME, "central-featured-logo")

    with allure.step("Создание скриншота логотипа"):
        # Делаем скриншот конкретного элемента
        logo_screenshot = logo.screenshot_as_png
        allure.attach(
            logo_screenshot,
            name="Wikipedia_Logo",
            attachment_type=allure.attachment_type.PNG
        )

    with allure.step("Создание скриншота всей страницы"):
        # Делаем скриншот всего экрана для отчета
        full_screenshot = driver.get_screenshot_as_png()
        allure.attach(
            full_screenshot,
            name="Full_Page_Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # Простая проверка на наличие текста (для успешного прохождения теста)
    assert "Wikipedia" in driver.title