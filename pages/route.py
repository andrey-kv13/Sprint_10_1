from pages.base import BasePage
from locators.route import RouteLocators
from locators.mode import ModeLocators
from config.config import Config


class RoutePage(BasePage):
    """Страница ввода маршрута (Шаг 1)"""
    
    def fill_route(self, from_address=None, to_address=None):
        """Заполняет форму маршрута"""
        from_address = from_address or Config.FROM_ADDRESS
        self.find_element(RouteLocators.FROM_INPUT).send_keys(from_address)
        to_address = to_address or Config.TO_ADDRESS
        self.find_element(RouteLocators.TO_INPUT).send_keys(to_address)
            
    def get_map_points(self):
        """Возвращает точки маршрута на карте"""
        return [
            self.get_element_text(RouteLocators.START_POINT),
            self.get_element_text(RouteLocators.END_POINT)
        ]
    
    def get_mode_picker(self):
        """Возвращает блок выбора режима"""
        return self.find_element(ModeLocators.TARIFF_PICKER)
    
    def get_route_info(self):
        """Возвращает информацию о маршруте"""
        return {
            'price': self.get_element_text(ModeLocators.ROUTE_PRICE),
            'time': self.get_element_text(ModeLocators.ROUTE_DURATION),
            'mode_picker': self.get_mode_picker()
        }

