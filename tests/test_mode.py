import pytest
import allure

from data.test_data import ModeData


@allure.epic("Такси")
@allure.feature("Режим поездки")
class TestMode:
    """Тесты для выбора режима и транспорта"""
    
    @allure.story("Выбор режима")
    @allure.title("Режим '{mode}': цена и время")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize(
        ("mode", "expected_time", "expected_price"),
        ModeData.MODES,
        ids=ModeData.MODES_IDS
    )
    def test_mode_price_and_time(self, mode_page, route_page, mode, expected_time, expected_price):
        """Тест: цена и время для режима"""
        with allure.step("Заполнить маршрут"):
            route_page.fill_route()
        
        with allure.step(f"Получить цену и время для режима '{mode}'"):
            result = mode_page.get_price_and_time(mode)
        
        with allure.step("Проверить цену"):
            assert result['price'] == expected_price, f"Цена '{result['price']}' не равна '{expected_price}'"
        
        with allure.step("Проверить время"):
            assert result['time'] == expected_time, f"Время '{result['time']}' не равно '{expected_time}'"
        
    @allure.story("Выбор транспорта")
    @allure.title("Транспорт '{transport_type}': цена и время")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize(
        ("transport_type", "expected_time", "expected_price"),
        ModeData.TRANSPORT_TYPES,
        ids=ModeData.TRANSPORT_IDS
    )
    def test_transport_price_and_time(self, mode_page, route_page, transport_type, expected_time, expected_price):
        """Тест: цена и время для типа транспорта в режиме 'Свой'"""
        with allure.step("Заполнить маршрут"):
            route_page.fill_route()
        
        with allure.step(f"Получить цену и время для транспорта '{transport_type}'"):
            result = mode_page.get_transport_price_and_time(transport_type)
        
        with allure.step("Проверить цену"):
            assert result['price'] == expected_price, f"Цена '{result['price']}' не равна '{expected_price}'"
        
        with allure.step("Проверить время"):
            assert result['time'] == expected_time, f"Время '{result['time']}' не равно '{expected_time}'"

    @allure.story("Кнопки действий")
    @allure.title("Кнопка 'Вызвать такси' активна при режиме Быстрый")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_call_taxi_button_active(self, mode_page, route_page):
        """Тест: кнопка 'Вызвать такси' активна при выборе режима Быстрый"""
        with allure.step("Заполнить маршрут"):
            route_page.fill_route()
        
        with allure.step("Проверить активность кнопки 'Вызвать такси'"):
            assert mode_page.is_call_taxi_button_active(), "Кнопка 'Вызвать такси' не активна"

    @allure.story("Кнопки действий")
    @allure.title("Кнопка 'Забронировать' активна при режиме Свой + Драйв")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_book_drive_button_active(self, mode_page, route_page):
        """Тест: кнопка 'Забронировать' активна при выборе режима Свой и типа Драйв"""
        with allure.step("Заполнить маршрут"):
            route_page.fill_route()
        
        with allure.step("Проверить активность кнопки 'Забронировать'"):
            assert mode_page.is_book_drive_button_active(), "Кнопка 'Забронировать' не активна"
