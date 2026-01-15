import pytest
import allure
from test_data import *
from pages.main_page import MainPage
from pages.header_page import HeaderPage
from pages.order_page import OrderPage
from urls import *


@allure.title("Тест на проверку заказа самоката")
class TestOrderPage:

    @allure.story("Проверка точек входа на страницу заказа")
    @pytest.mark.parametrize("button", ["header", "main_page"])
    def test_order_entry_points(
        self, open_main_page, header_page, order_page, main_page, button
    ):
        if button == "header":
            assert header_page.click_order_button_in_header() == ORDER_PAGE_URL
        else:
            assert main_page.click_order_button_main_page() == ORDER_PAGE_URL
        assert order_page.check_order_page_header() == FIRST_ORDER_PAGE_TITLE

    @allure.story("Проверка оформления заказа")
    @pytest.mark.parametrize("data", [ORDER_DATA_1, ORDER_DATA_2])
    def test_order(self, open_main_page, main_page, order_page, data, header_page):
        main_page.click_order_button_main_page()
        for field, value in data[0].items():
            order_page.input_field(field, value)

        order_page.click_further_button()
        order_page.input_delivery_date("delivery_date", data[1]["delivery_date"])
        order_page.input_rental_period(data[1]["rental_period"])
        order_page.input_color(data[1]["color"])
        order_page.input_field("commentary", data[1]["commentary"])
        order_page.click_order_button()
        order_page.click_place_order_yes_button()

        assert order_page.check_order_completed_window()
        assert (
            ORDER_COMPLETED_WINDOW_HEADER
            in order_page.check_order_completed_window_header()
        )
        order_page.click_order_status_button()
        assert header_page.click_scooter_logo() == MAIN_PAGE_URL
        assert DZEN_URL in header_page.click_yandex_logo()
