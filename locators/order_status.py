from selenium.webdriver.common.by import By


class OrderStatusLocators:
    """Локаторы для страницы статуса заказа (Шаг 5)"""
    
    # Заголовок и таймер
    TITLE = (By.XPATH, "//*[@class='order-header-title']")
    TIMER = (By.XPATH, "//*[@class='order-header-time']")
    HEADER_CONTENT = (By.XPATH, "//*[@class='order-header-content']")
    
    # Номер автомобиля и тариф
    CAR_NUMBER = (By.XPATH, "//*[@class='number']")
    CAR_NUMBER_CONTAINER = (By.XPATH, "//*[@class='order-number']")
    TARIFF_IMAGE = (By.XPATH, "//*[@class='order-number']//img")
    
    # Информация о водителе
    DRIVER_RATING = (By.XPATH, "//*[@class='order-btn-rating']")
    DRIVER_PHOTO = (By.XPATH, "//*[@class='order-button']//img")
    DRIVER_NAME = (By.XPATH, "//*[@class='order-btn-group'][1]/div[2]")
    
    # Кнопки управления
    DETAILS_BUTTON = (By.XPATH, "//button[following-sibling::div[text()='Детали']]")
    CANCEL_BUTTON = (By.XPATH, "//button[following-sibling::div[text()='Отменить']]")

