from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from config.config import Config
from selenium.common.exceptions import TimeoutException


class BasePage:
    """Базовый класс с общими методами для работы со страницами"""

    def __init__(self, driver):
        self.driver = driver
        self.timeout = Config.TIMEOUT
        self.wait = WebDriverWait(driver, Config.TIMEOUT)

    def find_element(self, locator):
        """Поиск элемента с ожиданием его видимости"""
        try:
            return self.wait.until(EC.visibility_of_element_located(locator))
        except TimeoutException:
            return None

    def find_elements(self, locator):
        """Поиск всех элементов по локатору"""
        try:
            return self.wait.until(EC.presence_of_all_elements_located(locator))
        except TimeoutException:
            return []

    def scroll_to_element(self, locator):
        """Скролл к указанному элементу"""
        element = self.find_element(locator)
        if element:
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

    def click(self, locator):
        """Клик по элементу со скроллом и ожиданием кликабельности"""
        try:
            self.scroll_to_element(locator)
            element = self.wait.until(EC.element_to_be_clickable(locator))
            try:
                element.click()
            except Exception:
                self.driver.execute_script("arguments[0].click();", element)
        except TimeoutException:
            pass

    def get_element_text(self, locator):
        """Получает текст элемента"""
        try:
            return self.find_element(locator).text
        except TimeoutException:
            return None

    def is_element_clickable(self, locator):
        """Проверяет, кликабелен ли элемент"""
        try:
            return self.wait.until(EC.element_to_be_clickable(locator)) is not None
        except TimeoutException:
            return False

    def is_element_visible(self, locator):
        """Проверяет, виден ли элемент на странице"""
        try:
            return self.wait.until(EC.visibility_of_element_located(locator)) is not None
        except TimeoutException:
            return False

    def wait_for_element_to_disappear(self, locator, timeout=None):
        """Ожидает исчезновения элемента со страницы"""
        wait_timeout = timeout if timeout else self.timeout
        try:
            WebDriverWait(self.driver, wait_timeout).until(EC.invisibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def wait_for_element_to_appear(self, locator, timeout=None):
        """Ожидает появления элемента на странице"""
        wait_timeout = timeout if timeout else self.timeout
        try:
            WebDriverWait(self.driver, wait_timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

