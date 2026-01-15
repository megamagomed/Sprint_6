import allure
from pages.base_page import BasePage
from locators.header_page_locators import HeaderPageLocators
from selenium.webdriver.support import expected_conditions as EC
from test_data import *
from urls import *


class HeaderPage(BasePage):

    @allure.step("Клик на логотип Яндекса")
    def click_yandex_logo(self):
        self.click_to_element(HeaderPageLocators.YANDEX_LOGO_LOCATOR)
        self.wait.until(EC.number_of_windows_to_be(2))
        self.driver.switch_to.window(self.driver.window_handles[-1])
        self.wait.until(EC.url_contains(DZEN_URL))
        return self.get_current_url()

    @allure.step("Клик на кнопку Заказать")
    def click_order_button_in_header(self):
        self.click_to_element(HeaderPageLocators.ORDER_BUTTON_IN_HEADER_LOCATOR)
        return self.get_current_url()

    @allure.step("Клик на логотип Самоката")
    def click_scooter_logo(self):
        self.click_to_element(HeaderPageLocators.SCOOTER_LOGO_LOCATOR)
        return self.get_current_url()
