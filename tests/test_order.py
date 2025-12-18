import pytest
import allure

from data.test_data import OrderDetailsData


@allure.epic("Такси")
@allure.feature("Заказ такси")
class TestOrder:
    """Тесты для заказа такси"""
    
    @allure.story("Поиск машины")
    @allure.title("Форма поиска машины отображается корректно")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_search_form(self, order_with_notebook, order_status_page):
        """Тест: форма поиска машины"""
        with allure.step("Получить заголовок страницы"):
            title = order_status_page.get_title()
        
        with allure.step("Проверить заголовок"):
            assert title == "Поиск машины", f"Заголовок '{title}' должен быть 'Поиск машины'"
        
        with allure.step("Проверить отображение таймера"):
            assert order_status_page.is_timer_displayed(), "Таймер не отображается"
        
        with allure.step("Проверить кнопку 'Отменить'"):
            assert order_status_page.is_cancel_button_displayed(), "Кнопка 'Отменить' не отображается"
        
        with allure.step("Проверить кнопку 'Детали'"):
            assert order_status_page.is_details_button_displayed(), "Кнопка 'Детали' не отображается"
        
        with allure.step("Проверить значение таймера"):
            assert order_status_page.is_timer_has_value(), "Таймер не имеет значения"
    
    @allure.story("Поиск машины")
    @allure.title("Машина найдена успешно")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_car_found(self, order_with_notebook, order_status_page):
        """Тест: машина найдена"""
        with allure.step("Ожидать завершения поиска машины"):
            order_status_page.wait_for_car_found(timeout=60)
        
        with allure.step("Получить информацию о водителе"):
            title = order_status_page.get_title()
            rating = order_status_page.get_driver_rating()
            driver_name = order_status_page.get_driver_name()
        
        with allure.step("Проверить заголовок"):
            assert "мин. и приедет" in title, f"Заголовок '{title}' должен содержать 'мин. и приедет'"
        
        with allure.step("Проверить расположение номера и тарифа"):
            assert order_status_page.is_car_number_and_tariff_in_top_right(), \
                "Номер авто и тариф не в правом верхнем углу"
        
        with allure.step("Проверить номер машины"):
            assert order_status_page.is_car_number_valid(), "Номер такси пустой"
        
        with allure.step("Проверить рейтинг водителя"):
            assert rating is not None, "Рейтинг водителя не отображается"
            assert order_status_page.is_rating_in_top_right_of_photo(), \
                "Рейтинг не в правом верхнем углу фото"
        
        with allure.step("Проверить имя водителя"):
            assert driver_name and len(driver_name) > 0, "Имя водителя не отображается"

    @allure.story("Детали заказа")
    @allure.title("Детали заказа: {field}")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize(
        ("field", "expected_text"),
        OrderDetailsData.DETAILS,
        ids=OrderDetailsData.DETAILS_IDS
    )
    def test_order_details(self, order_with_notebook, order_status_page, field, expected_text):
        """Тест: детали заказа"""
        with allure.step("Нажать кнопку 'Детали'"):
            order_status_page.click_details()

        with allure.step(f"Проверить поле '{field}'"):
            detail_text = order_status_page.get_order_detail(field)
            assert expected_text in detail_text, f"Поле '{field}' не содержит '{expected_text}'"
    
    @allure.story("Отмена заказа")
    @allure.title("Отмена заказа")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.xfail(reason="Баг: кнопка 'Отменить' не работает")
    def test_cancel_order(self, order_with_notebook, order_status_page):
        """Тест: отмена заказа"""
        with allure.step("Ожидать завершения поиска машины"):
            order_status_page.wait_for_car_found(timeout=60)
        
        with allure.step("Нажать кнопку 'Отменить'"):
            order_status_page.click_cancel()
        
        with allure.step("Проверить, что форма заказа исчезла"):
            assert not order_status_page.is_cancel_button_displayed(), \
                "Форма заказа не исчезла после отмены"
