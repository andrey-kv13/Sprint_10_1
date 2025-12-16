from pages.base import BasePage
from locators.mode import ModeLocators


class ModePage(BasePage):
    """Страница выбора режима и транспорта (Шаг 2)"""
    
    def select_mode(self, mode_name):
        """Выбирает режим маршрута"""
        modes = {
            "Оптимальный": ModeLocators.OPTIMAL_MODE,
            "Быстрый": ModeLocators.FAST_MODE,
            "Свой": ModeLocators.CUSTOM_MODE
        }
        if mode_name not in modes:
            raise ValueError(f"Неизвестный режим: {mode_name}")
        self.click(modes[mode_name])
    
    def get_price_and_time(self, mode_name):
        """Возвращает стоимость и время для режима"""
        self.select_mode(mode_name)
        return {
            'price': self.get_element_text(ModeLocators.ROUTE_PRICE),
            'time': self.get_element_text(ModeLocators.ROUTE_DURATION)
        }
    
    def get_transport_price_and_time(self, transport_type):
        """Возвращает стоимость и время для типа транспорта"""
        transport_map = {
            "Машина": ModeLocators.CAR_TYPE,
            "Пешком": ModeLocators.WALK_TYPE,
            "Такси": ModeLocators.TAXI_TYPE,
            "Велосипед": ModeLocators.BIKE_TYPE,
            "Самокат": ModeLocators.SCOOTER_TYPE,
            "Драйв": ModeLocators.DRIVE_TYPE
        }
        if transport_type not in transport_map:
            raise ValueError(f"Неизвестный тип транспорта: {transport_type}")
        
        self.click(ModeLocators.CUSTOM_MODE)
        self.find_element(ModeLocators.TRANSPORT_CONTAINER)
        self.click(transport_map[transport_type])
        
        return {
            'price': self.get_element_text(ModeLocators.ROUTE_PRICE),
            'time': self.get_element_text(ModeLocators.ROUTE_DURATION)
        }
    
    def is_call_taxi_button_active(self):
        """Проверяет, что кнопка 'Вызвать такси' активна"""
        self.select_mode("Быстрый")
        return self.is_element_clickable(ModeLocators.CALL_TAXI_BUTTON)
    
    def is_book_drive_button_active(self):
        """Проверяет, что кнопка 'Забронировать' активна при выборе Драйв"""
        self.click(ModeLocators.CUSTOM_MODE)
        self.click(ModeLocators.DRIVE_TYPE)
        return self.is_element_clickable(ModeLocators.BOOK_DRIVE_BUTTON)
