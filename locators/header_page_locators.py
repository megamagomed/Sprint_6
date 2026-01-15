from selenium.webdriver.common.by import By

class HeaderPageLocators:
    YANDEX_LOGO_LOCATOR = [By.XPATH, '//*[@id="root"]//img[@alt="Yandex"]']
    SCOOTER_LOGO_LOCATOR = [By.XPATH, '//*[@id="root"]//img[@alt="Scooter"]']
    ORDER_BUTTON_IN_HEADER_LOCATOR = [By.XPATH, '//*[contains(@class,"Header")]//button[text()="Заказать"]']
    