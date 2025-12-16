from pages.base import BasePage
from locators.mode import ModeLocators
from locators.order_form import OrderFormLocators


class OrderFormPage(BasePage):
    """Страница формы заказа такси (Шаг 4)"""
    
    def click_call_taxi(self):
        """Кликает на кнопку 'Вызвать такси'"""
        self.click(ModeLocators.CALL_TAXI_BUTTON)
    
    def fill_form_with_notebook(self):
        """Заполняет форму заказа с опцией столика для ноутбука"""
        self.click(OrderFormLocators.REQUIREMENTS_HEADER)
        self.click(OrderFormLocators.NOTEBOOK_TABLE_TOGGLE)
        self.click(OrderFormLocators.SUBMIT_ORDER_BUTTON)

