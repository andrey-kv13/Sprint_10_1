from selenium.webdriver.common.by import By


class ModeLocators:
    """Локаторы для выбора режима и транспорта (Шаг 2)"""
    
    # Режимы маршрута
    OPTIMAL_MODE = (By.XPATH, "//*[text()='Оптимальный']")
    FAST_MODE = (By.XPATH, "//*[text()='Быстрый']")
    CUSTOM_MODE = (By.XPATH, "//*[text()='Свой']")
    
    # Контейнер выбора тарифа
    TARIFF_PICKER = (By.XPATH, "//div[@class='type-picker shown']")
    
    # Типы транспорта
    TRANSPORT_CONTAINER = (By.XPATH, "//*[@class='types-container']")
    CAR_TYPE = (By.XPATH, "//*[@class='types-container']//*[@class='type'][1]")
    WALK_TYPE = (By.XPATH, "//*[@class='types-container']//*[@class='type'][2]")
    TAXI_TYPE = (By.XPATH, "//*[@class='types-container']//*[@class='type active']")
    BIKE_TYPE = (By.XPATH, "//*[@class='types-container']//*[@class='type'][3]")
    SCOOTER_TYPE = (By.XPATH, "//*[@class='types-container']//*[@class='type'][4]")
    DRIVE_TYPE = (By.XPATH, "//*[@class='types-container']//*[@class='type drive']")
    
    # Информация о маршруте
    ROUTE_PRICE = (By.XPATH, "//div[@class='results-text']//div[@class='text']")
    ROUTE_DURATION = (By.XPATH, "//div[@class='results-text']//div[@class='duration']")
    
    # Кнопки действий
    CALL_TAXI_BUTTON = (By.XPATH, "//button[text()='Вызвать такси']")
    BOOK_DRIVE_BUTTON = (By.XPATH, "//button[text()='Забронировать']")

