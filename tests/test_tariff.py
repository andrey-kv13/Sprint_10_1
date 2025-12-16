import pytest
import allure

from data.test_data import TariffData, OrderFormData


@allure.epic("Такси")
@allure.feature("Тарифы")
class TestTariff:
    """Тесты для информации о тарифах"""
    
    @allure.story("Отображение тарифов")
    @allure.title("Отображается 6 тарифов, один активный")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_tariffs_displayed(self, route_page, order_form_page, tariff_page):
        """Тест: отображается 6 тарифов, один из них активный"""
        with allure.step("Заполнить маршрут"):
            route_page.fill_route()
        
        with allure.step("Нажать 'Вызвать такси'"):
            order_form_page.click_call_taxi()
        
        with allure.step("Проверить количество тарифов"):
            tariffs_count = tariff_page.get_tariffs_count()
            assert tariffs_count == TariffData.TARIFFS_COUNT, \
                f"Количество тарифов {tariffs_count} не равно {TariffData.TARIFFS_COUNT}"
        
        with allure.step("Проверить, что один тариф активен"):
            assert tariff_page.is_one_tariff_active(), "Нет активного тарифа"
    
    @allure.story("Описание тарифа")
    @allure.title("Тариф '{tariff_name}': описание")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize(
        ("tariff_name", "expected_description"),
        TariffData.TARIFFS,
        ids=TariffData.TARIFFS_IDS
    )
    def test_tariff_description(self, route_page, order_form_page, tariff_page, tariff_name, expected_description):
        """Тест: описание тарифа"""
        with allure.step("Заполнить маршрут"):
            route_page.fill_route()
        
        with allure.step("Нажать 'Вызвать такси'"):
            order_form_page.click_call_taxi()
        
        with allure.step(f"Получить описание тарифа '{tariff_name}'"):
            description = tariff_page.get_tariff_description(tariff_name)
        
        with allure.step("Проверить описание"):
            assert description == expected_description, \
                f"Описание '{description}' не равно '{expected_description}'"
    
    @allure.story("Форма заказа")
    @allure.title("Поле формы: {field_name}")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize(
        "field_name",
        OrderFormData.FORM_FIELDS,
        ids=OrderFormData.FORM_FIELDS_IDS
    )
    def test_order_form_fields(self, route_page, order_form_page, tariff_page, field_name):
        """Тест: поля формы заказа"""
        with allure.step("Заполнить маршрут"):
            route_page.fill_route()
        
        with allure.step("Нажать 'Вызвать такси'"):
            order_form_page.click_call_taxi()
        
        with allure.step(f"Получить текст поля '{field_name}'"):
            field_text = tariff_page.get_order_form_field(field_name)
        
        with allure.step("Проверить текст поля"):
            assert field_text == field_name, f"Текст поля '{field_text}' не равен '{field_name}'"
