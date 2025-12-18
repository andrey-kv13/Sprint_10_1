from selenium.webdriver.common.by import By


class RouteLocators:
    """Локаторы для ввода маршрута (Шаг 1)"""
    
    # Поля ввода адресов
    FROM_INPUT = (By.ID, "from")
    TO_INPUT = (By.ID, "to")
    
    # Точки на карте
    START_POINT = (By.XPATH, "//*[text()='Зубовский бульвар, 37']")
    END_POINT = (By.XPATH, "//*[text()='улица Хамовнический Вал, 34']")

