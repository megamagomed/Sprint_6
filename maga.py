from selenium.webdriver.common.by import By

class OrderPageLocators:
    NAME_INPUT_LOCATOR = By.XPATH, '//input[@placeholder = "* ммя"]'
    SURNAME_INPUT_LOCATOR = By.XPATH, '//input[@placeholder = "* Фамилия"]'
    ADDRESS_INPUT_LOCATOR = By.XPATH, '//input[@placeholder = "* Адрес: куда привезти заказ"]'
    UNDEGROUND_INPUT_LOCATOR = By.XPATH, '//input[@placeholder = "* Станция метро"]'
    PHONE_INPUT_LOCATOR = By.XPATH, '//input[@placeholder = "* Телефон: на него позвонит курьер"]'
    FURTHER_BUTTON_LOCATOR = By.XPATH, '//button[text() = "Далее"]'
    DATE_INPUT_LOCATOR = By.XPATH, '//input[@placeholder = "* Когда привезти самокат"]'
    RENTAL_DROP_DOWN_LOCATOR = By.XPATH, '//*[@class = "Dropdown-control"]'
    RENTAL_PERIOD_LOCATOR =By.XPATH, '//*[text() = "{}"]'
    SCOOTER_COLOR_LOCATOR = By.ID, '{}'
    COMMENT_LOCATOR = By.XPATH, '//input[@placeholder="Комментарий для курьера"]'
    BACK_BUTTON = By.XPATH, '//*[contains(@class, "Order_Buttons")]/button[text() = "Назад"]'
    ORDER_BUTTON =By.XPATH, '//*[contains(@class, "Order_Buttons")]//button[text() = "Заказать"]'
    ORDER_HEADER_LOCATOR = By.XPATH, '//*[contains(@class, "Order_Header")]'
    ORDER_FORM_LOCATOR = By.XPATH, '//*[contains(@class, "Order_Form")]'
    place_order_yes_button = By.XPATH, '//*[contains(@class, "Order_Buttons")]//button[text() = "Да"]'
    order_completed_window = By.XPATH, '//*[contains(@class, "Order_ModalHeader")]'

locator = OrderPageLocators.__dict__
print(locator)