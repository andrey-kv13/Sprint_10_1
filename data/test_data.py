"""Тестовые данные для автотестов"""

import pytest


class RouteData:
    """Данные для тестов маршрута"""
    SAME_POINTS_PRICE = "Авто Бесплатно"
    SAME_POINTS_TIME = "В пути 0 мин."


class ModeData:
    """Данные для тестов режимов"""
    
    # Данные для test_mode_price_and_time
    MODES = [
        ("Оптимальный", "В пути 3 мин.", "Авто ~ 40 руб."),
        ("Быстрый", "В пути 3 мин.", "Такси ~ 181 руб.")
    ]
    MODES_IDS = ["optimal", "fast"]
    
    # Данные для test_transport_price_and_time
    TRANSPORT_TYPES = [
        ("Машина", "В пути 3 мин.", "Авто ~ 40 руб."),
        ("Пешком", "В пути 45 мин.", "Пешком Бесплатно"),
        ("Такси", "В пути 3 мин.", "Такси ~ 181 руб."),
        ("Велосипед", "В пути 15 мин.", "Велосипед ~ 9 руб."),
        ("Самокат", "В пути 18 мин.", "Самокат ~ 17 руб."),
        ("Драйв", "В пути 3 мин.", "Драйв ~ 168 руб.")
    ]
    TRANSPORT_IDS = ["car", "walk", "taxi", "bike", "scooter", "drive"]


class TariffData:
    """Данные для тестов тарифов"""
    
    TARIFFS_COUNT = 6
    
    # Данные для test_tariff_description (с xfail для багов)
    TARIFFS = [
        ("Рабочий", "Для деловых особ, которых отвлекают"),
        pytest.param("Сонный", "Для тех, кто не выспался", marks=pytest.mark.xfail(reason="Баг: текст не соответствует ТЗ")),
        ("Отпускной", "Если пришла пора отдохнуть"),
        pytest.param("Разговорчивый", "Если мысли не выходят из головы", marks=pytest.mark.xfail(reason="Баг: текст не соответствует ТЗ")),
        ("Утешительный", "Если хочется свернуться калачиком"),
        ("Глянцевый", "Если нужно блистать")
    ]
    TARIFFS_IDS = ["work", "sleepy", "vacation", "talkative", "comfort", "glossy"]


class OrderFormData:
    """Данные для тестов формы заказа"""
    
    # Данные для test_order_form_fields
    FORM_FIELDS = [
        "Телефон",
        "Способ оплаты",
        "Комментарий водителю...",
        "Требования к заказу"
    ]
    FORM_FIELDS_IDS = ["phone", "payment", "comment", "requirements"]


class OrderDetailsData:
    """Данные для тестов деталей заказа"""
    
    # Данные для test_order_details
    DETAILS = [
        ("Адрес подачи", "Зубовский бульвар, 37"),
        ("Адрес назначения", "улица Хамовнический Вал, 34"),
        ("Способ оплаты", "Наличные"),
        ("Еще про поездку", "Еще про поездку"),
        ("Стоимость", "₽")
    ]
    DETAILS_IDS = ["pickup", "destination", "payment", "trip_info", "cost"]

