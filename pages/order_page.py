import allure
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators
from selenium.webdriver.common.keys import Keys


class OrderPage(BasePage):
    FIELD_TO_LOCATOR = {
        "name": OrderPageLocators.NAME_INPUT_LOCATOR,
        "surname": OrderPageLocators.SURNAME_INPUT_LOCATOR,
        "address": OrderPageLocators.ADDRESS_INPUT_LOCATOR,
        "undeground": OrderPageLocators.UNDEGROUND_INPUT_LOCATOR,
        "phone": OrderPageLocators.PHONE_INPUT_LOCATOR,
        "delivery_date": OrderPageLocators.DATE_INPUT_LOCATOR,
        "commentary": OrderPageLocators.COMMENT_LOCATOR,
    }

    @allure.step("Проверка заголовка страницы заказа")
    def check_order_page_header(self):
        return self.get_text_from_element(OrderPageLocators.ORDER_HEADER_LOCATOR)

    @allure.step("Ввод значения в поле: {field_name}")
    def input_field(self, field_name, value):
        if field_name == "undeground":
            self.click_to_element(OrderPageLocators.UNDEGROUND_INPUT_LOCATOR)
            locator = self.format_locators(
                OrderPageLocators.UNDEGROUND_STATION_BUTTON, value
            )
            self.click_to_element(locator)
        else:
            self.add_text_to_element(self.FIELD_TO_LOCATOR[field_name], value)

    @allure.step("Ввод даты доставки: {value}")
    def input_delivery_date(self, field_name, value):
        self.add_text_to_element(self.FIELD_TO_LOCATOR[field_name], value)
        self.add_text_to_element(self.FIELD_TO_LOCATOR[field_name], Keys.ENTER)

    @allure.step("Клик по кнопке «Далее»")
    def click_further_button(self):
        self.click_to_element(OrderPageLocators.FURTHER_BUTTON_LOCATOR)

    @allure.step("Выбор срока аренды: {period}")
    def input_rental_period(self, period):
        self.click_to_element(OrderPageLocators.RENTAL_DROP_DOWN_LOCATOR)
        formatted_locator = self.format_locators(
            OrderPageLocators.RENTAL_PERIOD_LOCATOR, period
        )
        self.click_to_element(formatted_locator)

    @allure.step("Выбор цвета: {color}")
    def input_color(self, color):
        formatted_locator = self.format_locators(
            OrderPageLocators.SCOOTER_COLOR_LOCATOR, color
        )
        self.click_to_element(formatted_locator)

    @allure.step("Клик по кнопке заказать на странице заказа")
    def click_order_button(self):
        self.click_to_element(OrderPageLocators.ORDER_BUTTON)

    @allure.step("Клик по кнопке Да в окне 'Оформить заказ'")
    def click_place_order_yes_button(self):
        self.click_to_element(OrderPageLocators.PLACE_ORDER_YES_BUTTON)

    @allure.step("Проверка появления окна об успешном создании заказа")
    def check_order_completed_window(self):
        return self.find_element_with_wait(OrderPageLocators.ORDER_COMPLETED_WINDOW)

    @allure.step("Проверка заголовка окна об успешном создании заказа")
    def check_order_completed_window_header(self):
        return self.get_text_from_element(
            OrderPageLocators.ORDER_COMPLETED_WINDOW_HEADER
        )
    @allure.step("Клик по кнопке статус заказа")
    def click_order_status_button(self):
        self.click_to_element(OrderPageLocators.ORDER_STATUS_BUTTON)