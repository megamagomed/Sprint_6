import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from selenium.common.exceptions import TimeoutException as TE
from test_data import *


class MainPage(BasePage):
    @allure.step("Клик по кнопке 'да все привыкли'")
    def accept_cookies(self):
        try:
            self.click_to_element(MainPageLocators.COOKIES_BUTTON_LOCATOR)
        except TE:
            pass

    @allure.step("Клик по кнопке 'Заказать' на главной странице")
    def click_order_button_main_page(self):
        self.click_to_element(MainPageLocators.ORDER_BUTTON_LOCATOR)
        return self.get_current_url()

    def click_to_question(self, num):
        locator_q_formatted = self.format_locators(
            MainPageLocators.QUESTION_LOCATOR, num
        )
        self.scroll_to_element(MainPageLocators.QS_TO_SCROLL_LOCATOR)
        self.click_to_element(locator_q_formatted)

    def get_answer_text(self, num):
        locator_a_formatted = self.format_locators(MainPageLocators.ANSWER_LOCATOR, num)
        return self.get_text_from_element(locator_a_formatted)

    @allure.step("Проверка ответа {num}")
    def check_answer(self, num):
        self.click_to_question(num)
        return self.get_answer_text(num)

    @allure.step("Проверка вопроса {num}")
    def check_question(self, num):
        locator_q_formatted = self.format_locators(
            MainPageLocators.QUESTION_LOCATOR, num
        )
        return self.get_text_from_element(locator_q_formatted)

    
