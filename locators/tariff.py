from selenium.webdriver.common.by import By


class TariffLocators:
    """Локаторы для выбора тарифа такси (Шаг 3)"""
    
    # Все тарифы (только в видимом блоке)
    ALL_TARIFFS = (By.XPATH, "//div[@class='tariff-picker shown']//div[@class='tariff-cards']/div[contains(@class, 'tcard')]")
    ACTIVE_TARIFF = (By.XPATH, "//div[@class='tariff-picker shown']//div[contains(@class, 'tcard') and contains(@class, 'active')]")
    
    # Классы такси
    WORK_CLASS = (By.XPATH, "//*[text()='Рабочий']")
    SLEEPY_CLASS = (By.XPATH, "//*[text()='Сонный']")
    VACATION_CLASS = (By.XPATH, "//*[text()='Отпускной']")
    TALKATIVE_CLASS = (By.XPATH, "//*[text()='Разговорчивый']")
    COMFORT_CLASS = (By.XPATH, "//*[text()='Утешительный']")
    GLOSSY_CLASS = (By.XPATH, "//*[text()='Глянцевый']")
    
    # Иконки информации о тарифе
    WORK_INFO_ICON = (By.XPATH, "//div[contains(@class, 'tcard')][.//img[@alt='Рабочий']]//button[@customclass='tcard-i']")
    SLEEPY_INFO_ICON = (By.XPATH, "//div[contains(@class, 'tcard')][.//img[@alt='Сонный']]//button[@customclass='tcard-i']")
    VACATION_INFO_ICON = (By.XPATH, "//div[contains(@class, 'tcard')][.//img[@alt='Отпускной']]//button[@customclass='tcard-i']")
    TALKATIVE_INFO_ICON = (By.XPATH, "//div[contains(@class, 'tcard')][.//img[@alt='Разговорчивый']]//button[@customclass='tcard-i']")
    COMFORT_INFO_ICON = (By.XPATH, "//div[contains(@class, 'tcard')][.//img[@alt='Утешительный']]//button[@customclass='tcard-i']")
    GLOSSY_INFO_ICON = (By.XPATH, "//div[contains(@class, 'tcard')][.//img[@alt='Глянцевый']]//button[@customclass='tcard-i']")
    
    # Текст описания тарифов
    WORK_DESCRIPTION = (By.XPATH, "//*[contains(text(), 'Для деловых особ, которых отвлекают')]")
    SLEEPY_DESCRIPTION = (By.XPATH, "//*[contains(text(), 'Для тех, кто не выспался')]")
    VACATION_DESCRIPTION = (By.XPATH, "//*[contains(text(), 'Если пришла пора отдохнуть')]")
    TALKATIVE_DESCRIPTION = (By.XPATH, "//*[contains(text(), 'Если мысли не выходят из головы')]")
    COMFORT_DESCRIPTION = (By.XPATH, "//*[contains(text(), 'Если хочется свернуться калачиком')]")
    GLOSSY_DESCRIPTION = (By.XPATH, "//*[contains(text(), 'Если нужно блистать')]")

