import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from config.config import Config
from pages.route import RoutePage
from pages.mode import ModePage
from pages.tariff import TariffPage
from pages.order_form import OrderFormPage
from pages.order_status import OrderStatusPage


@pytest.fixture(scope="function")
def driver():
    """Фикстура для создания и закрытия драйвера браузера"""
    chrome_options = Options()
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--start-maximized")
    
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()
    driver.get(Config.BASE_URL)
    
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def config():
    """Фикстура для настроек"""
    return Config()


# === Page Object фикстуры ===

@pytest.fixture(scope="function")
def route_page(driver):
    """Фикстура для RoutePage"""
    return RoutePage(driver)


@pytest.fixture(scope="function")
def mode_page(driver):
    """Фикстура для ModePage"""
    return ModePage(driver)


@pytest.fixture(scope="function")
def tariff_page(driver):
    """Фикстура для TariffPage"""
    return TariffPage(driver)


@pytest.fixture(scope="function")
def order_form_page(driver):
    """Фикстура для OrderFormPage"""
    return OrderFormPage(driver)


@pytest.fixture(scope="function")
def order_status_page(driver):
    """Фикстура для OrderStatusPage"""
    return OrderStatusPage(driver)


# === Составные фикстуры ===

@pytest.fixture(scope="function")
def order_with_notebook(route_page, order_form_page, tariff_page):
    """Фикстура для заказа такси с ноутбуком"""
    with allure.step("Заполнить маршрут"):
        route_page.fill_route()
    with allure.step("Нажать 'Вызвать такси'"):
        order_form_page.click_call_taxi()
    with allure.step("Выбрать тариф 'Рабочий'"):
        tariff_page.get_tariff_description('Рабочий')
    with allure.step("Заполнить форму с ноутбуком"):
        order_form_page.fill_form_with_notebook()
    return order_form_page
