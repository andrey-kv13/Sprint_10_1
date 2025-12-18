from selenium.webdriver.common.by import By


class OrderDetailsLocators:
    """Локаторы для блока деталей заказа (Шаг 6)"""
    
    # Адреса
    PICKUP_ADDRESS = (By.XPATH, "//div[@class='order-details-row'][1]//div[@class='o-d-h']")
    DESTINATION_ADDRESS = (By.XPATH, "//div[@class='order-details-row'][2]//div[@class='o-d-h']")
    
    # Способ оплаты
    PAYMENT_METHOD = (By.XPATH, "//div[@class='order-details-row'][3]//div[@class='o-d-h']")
    
    # Информация о поездке
    TRIP_INFO = (By.XPATH, "//div[@class='order-details-row'][4]//div[@class='o-d-h']")
    TRIP_COST = (By.XPATH, "//div[@class='order-details-row'][4]//div[@class='o-d-sh']")

