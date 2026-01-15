from selenium.webdriver.common.by import By

class MainPageLocators:
    QUESTION_LOCATOR =  By.XPATH, '//*[@id = "accordion__heading-{}"]'
    ANSWER_LOCATOR = By.XPATH, '//*[@id = "accordion__panel-{}"]'
    QS_TO_SCROLL_LOCATOR = By.XPATH, '//*[@id = "accordion__heading-7"]'
    COOKIES_BUTTON_LOCATOR = By.ID, 'rcc-confirm-button'
    ORDER_BUTTON_LOCATOR = By.XPATH, '//*[contains(@class, "FinishButton")]/button[text()="Заказать"]'