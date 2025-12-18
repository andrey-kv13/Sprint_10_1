from selenium.webdriver.common.by import By


class OrderFormLocators:
    """Локаторы для формы заказа такси (Шаг 4)"""
    
    # Кнопка оформления заказа
    SUBMIT_ORDER_BUTTON = (By.XPATH, "//*[text()='Ввести номер и заказать']")
    
    # Поля формы
    PHONE_BUTTON = (By.XPATH, "//*[@class='np-text']")
    PAYMENT_BUTTON = (By.XPATH, "//*[@class='pp-text']")
    COMMENT_INPUT = (By.XPATH, "//*[@for='comment']")
    
    # Требования к заказу
    REQUIREMENTS_HEADER = (By.XPATH, "//div[text()='Требования к заказу']")
    NOTEBOOK_TABLE_TOGGLE = (By.XPATH, "//*[@class='slider round']")

