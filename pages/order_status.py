from pages.base import BasePage
from locators.order_status import OrderStatusLocators
from locators.order_details import OrderDetailsLocators


class OrderStatusPage(BasePage):
    """Страница статуса заказа (Шаг 5-6)"""
    
    # === Основная информация ===
    
    def get_title(self):
        """Возвращает заголовок страницы"""
        return self.get_element_text(OrderStatusLocators.TITLE)
    
    def get_timer(self):
        """Возвращает таймер ожидания"""
        return self.get_element_text(OrderStatusLocators.TIMER)
    
    def get_car_number(self):
        """Возвращает номер автомобиля"""
        return self.get_element_text(OrderStatusLocators.CAR_NUMBER)
    
    # === Информация о водителе ===
    
    def get_driver_rating(self):
        """Возвращает рейтинг водителя"""
        return self.get_element_text(OrderStatusLocators.DRIVER_RATING)

    def get_driver_name(self):
        """Возвращает имя водителя"""
        return self.get_element_text(OrderStatusLocators.DRIVER_NAME)
    
    # === Кнопки ===
    
    def click_details(self):
        """Кликает на кнопку 'Детали'"""
        self.click(OrderStatusLocators.DETAILS_BUTTON)
    
    def click_cancel(self):
        """Кликает на кнопку 'Отменить'"""
        self.click(OrderStatusLocators.CANCEL_BUTTON)
    
    # === Проверки видимости ===

    def is_timer_displayed(self):
        """Проверяет, что таймер отображается"""
        return self.is_element_visible(OrderStatusLocators.TIMER)

    def is_cancel_button_displayed(self):
        """Проверяет, что кнопка 'Отменить' отображается"""
        return self.is_element_visible(OrderStatusLocators.CANCEL_BUTTON)

    def is_details_button_displayed(self):
        """Проверяет, что кнопка 'Детали' отображается"""
        return self.is_element_visible(OrderStatusLocators.DETAILS_BUTTON)

    def is_car_number_displayed(self):
        """Проверяет, что номер автомобиля отображается"""
        return self.is_element_visible(OrderStatusLocators.CAR_NUMBER)

    def is_timer_has_value(self):
        """Проверяет, что таймер содержит значение"""
        timer_text = self.get_timer()
        return timer_text is not None and len(timer_text.strip()) > 0

    def is_car_number_valid(self):
        """Проверяет, что номер автомобиля непустой"""
        number = self.get_car_number()
        return number is not None and len(number.strip()) > 0
    
    # === Ожидание ===

    def wait_for_car_found(self, timeout=60):
        """Ожидает окончания поиска машины"""
        timer_disappeared = self.wait_for_element_to_disappear(OrderStatusLocators.TIMER, timeout)
        if not timer_disappeared:
            return False
        return self.wait_for_element_to_appear(OrderStatusLocators.CAR_NUMBER, timeout=10)
    
    # === Проверки расположения ===

    def is_rating_in_top_right_of_photo(self):
        """Проверяет, что рейтинг в правом верхнем углу фото"""
        photo = self.find_element(OrderStatusLocators.DRIVER_PHOTO)
        rating = self.find_element(OrderStatusLocators.DRIVER_RATING)
        
        if not photo or not rating:
            return False
        
        photo_location = photo.location
        photo_size = photo.size
        rating_location = rating.location
        
        is_on_right = rating_location['x'] >= photo_location['x'] + photo_size['width'] / 2
        is_on_top = rating_location['y'] <= photo_location['y'] + photo_size['height'] / 2
        
        return is_on_right and is_on_top

    def is_car_number_and_tariff_in_top_right(self):
        """Проверяет, что номер авто и тариф в правом верхнем углу"""
        header = self.find_element(OrderStatusLocators.HEADER_CONTENT)
        car_number_container = self.find_element(OrderStatusLocators.CAR_NUMBER_CONTAINER)
        tariff_image = self.find_element(OrderStatusLocators.TARIFF_IMAGE)
        
        if not header or not car_number_container or not tariff_image:
            return False
        
        if not self.is_car_number_displayed():
            return False
        
        header_location = header.location
        header_size = header.size
        number_location = car_number_container.location
        
        header_center_x = header_location['x'] + header_size['width'] / 2
        header_center_y = header_location['y'] + header_size['height'] / 2
        
        is_on_right = number_location['x'] >= header_center_x
        is_on_top = number_location['y'] <= header_center_y
        
        return is_on_right and is_on_top
    
    # === Детали заказа ===
    
    def get_order_detail(self, field):
        """Возвращает текст поля деталей заказа"""
        fields = {
            "Адрес подачи": OrderDetailsLocators.PICKUP_ADDRESS,
            "Адрес назначения": OrderDetailsLocators.DESTINATION_ADDRESS,
            "Способ оплаты": OrderDetailsLocators.PAYMENT_METHOD,
            "Еще про поездку": OrderDetailsLocators.TRIP_INFO,
            "Стоимость": OrderDetailsLocators.TRIP_COST
        }
        if field not in fields:
            raise ValueError(f"Неизвестное поле: {field}")
        
        return self.get_element_text(fields[field])

