from pages.base import BasePage
from locators.tariff import TariffLocators
from locators.order_form import OrderFormLocators


class TariffPage(BasePage):
    """Страница информации о тарифах такси (Шаг 3)"""
    
    def get_tariffs_count(self):
        """Возвращает количество тарифов"""
        tariffs = self.find_elements(TariffLocators.ALL_TARIFFS)
        return len(tariffs)
    
    def is_one_tariff_active(self):
        """Проверяет, что ровно один тариф активен"""
        active_tariff = self.find_element(TariffLocators.ACTIVE_TARIFF)
        return active_tariff is not None
    
    def get_tariff_description(self, tariff_name):
        """Возвращает описание тарифа"""
        tariffs = {
            "Рабочий": (TariffLocators.WORK_CLASS, TariffLocators.WORK_INFO_ICON, TariffLocators.WORK_DESCRIPTION),
            "Сонный": (TariffLocators.SLEEPY_CLASS, TariffLocators.SLEEPY_INFO_ICON, TariffLocators.SLEEPY_DESCRIPTION),
            "Отпускной": (TariffLocators.VACATION_CLASS, TariffLocators.VACATION_INFO_ICON, TariffLocators.VACATION_DESCRIPTION),
            "Разговорчивый": (TariffLocators.TALKATIVE_CLASS, TariffLocators.TALKATIVE_INFO_ICON, TariffLocators.TALKATIVE_DESCRIPTION),
            "Утешительный": (TariffLocators.COMFORT_CLASS, TariffLocators.COMFORT_INFO_ICON, TariffLocators.COMFORT_DESCRIPTION),
            "Глянцевый": (TariffLocators.GLOSSY_CLASS, TariffLocators.GLOSSY_INFO_ICON, TariffLocators.GLOSSY_DESCRIPTION)
        }
        if tariff_name not in tariffs:
            raise ValueError(f"Неизвестный тариф: {tariff_name}")
        
        tariff_class, info_icon, description = tariffs[tariff_name]
        self.click(tariff_class)
        self.click(info_icon)
        return self.get_element_text(description)
    
    def get_order_form_field(self, field_name):
        """Возвращает текст поля формы заказа"""
        fields = {
            "Телефон": OrderFormLocators.PHONE_BUTTON,
            "Способ оплаты": OrderFormLocators.PAYMENT_BUTTON,
            "Комментарий водителю...": OrderFormLocators.COMMENT_INPUT,
            "Требования к заказу": OrderFormLocators.REQUIREMENTS_HEADER
        }
        if field_name not in fields:
            raise ValueError(f"Неизвестное поле: {field_name}")
        
        return self.get_element_text(fields[field_name])

