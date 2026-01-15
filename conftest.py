import pytest
from selenium import webdriver
from test_data import *
from pages.main_page import MainPage
from pages.base_page import BasePage
from pages.header_page import HeaderPage
from pages.order_page import OrderPage
from urls import *

@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    yield driver
    driver.quit()

@pytest.fixture
def main_page(driver):
    page = MainPage(driver)
    return page

@pytest.fixture
def header_page(driver):
    page = HeaderPage(driver)
    return page

@pytest.fixture
def order_page(driver):
    page = OrderPage(driver)
    return page

@pytest.fixture
def open_main_page(main_page):
    main_page.go_to_url(MAIN_PAGE_URL)
    main_page.accept_cookies()
    return main_page

