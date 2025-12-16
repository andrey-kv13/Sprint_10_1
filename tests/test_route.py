import allure

from data.test_data import RouteData


@allure.epic("Такси")
@allure.feature("Маршрут")
class TestRoute:
    """Тесты для ввода и отображения маршрута"""
    
    @allure.story("Ввод маршрута")
    @allure.title("Точки маршрута отображаются на карте")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_route_points_displayed(self, route_page, config):
        """Тест: точки маршрута отображаются на карте"""
        with allure.step("Заполнить маршрут"):
            route_page.fill_route()
        
        with allure.step("Получить точки маршрута"):
            points = route_page.get_map_points()
        
        with allure.step("Проверить точку отправления"):
            assert points[0] == config.FROM_ADDRESS, \
                f"Точка отправления '{points[0]}' не равна '{config.FROM_ADDRESS}'"
        
        with allure.step("Проверить точку назначения"):
            assert points[1] == config.TO_ADDRESS, \
                f"Точка назначения '{points[1]}' не равна '{config.TO_ADDRESS}'"
    
    @allure.story("Расчет маршрута")
    @allure.title("Маршрут с одинаковыми точками - бесплатно")
    @allure.severity(allure.severity_level.NORMAL)
    def test_route_same_points(self, route_page, config):
        """Тест: маршрут с одинаковыми точками"""
        with allure.step("Заполнить маршрут с одинаковыми точками"):
            route_page.fill_route(config.FROM_ADDRESS, config.FROM_ADDRESS)
        
        with allure.step("Получить информацию о маршруте"):
            route_info = route_page.get_route_info()

        with allure.step("Проверить цену"):
            assert route_info['price'] == RouteData.SAME_POINTS_PRICE, \
                f"Цена '{route_info['price']}' должна быть '{RouteData.SAME_POINTS_PRICE}'"
        
        with allure.step("Проверить время"):
            assert route_info['time'] == RouteData.SAME_POINTS_TIME, \
                f"Время '{route_info['time']}' должно быть '{RouteData.SAME_POINTS_TIME}'"
        
        with allure.step("Проверить блок выбора режима"):
            assert route_info['mode_picker'] is not None, "Блок выбора режима должен отображаться"
        
    @allure.story("Расчет маршрута")
    @allure.title("Маршрут с разными точками")
    @allure.severity(allure.severity_level.NORMAL)
    def test_route_different_points(self, route_page, config):
        """Тест: маршрут с разными точками"""
        with allure.step("Заполнить маршрут с разными точками"):
            route_page.fill_route(config.FROM_ADDRESS, config.TO_ADDRESS)
        
        with allure.step("Получить блок выбора режима"):
            mode_picker = route_page.get_mode_picker()
        
        with allure.step("Проверить отображение блока"):
            assert mode_picker is not None, "Блок выбора режима должен отображаться"
