import pytest
import allure
from test_data import *
from pages.main_page import MainPage
from urls import MAIN_PAGE_URL

@allure.title("Тесты на проверку вопросов")
class TestMainPage:

    @pytest.mark.parametrize("num", answers_numbers)
    def test_questions_and_answers(self, num, main_page):
        main_page.go_to_url(MAIN_PAGE_URL)
        main_page.accept_cookies()
        with allure.step(f"Проверка вопроса {QUESTIONS[num]} и ответа {ANSWERS[num]}"):
            assert main_page.check_question(num) == QUESTIONS[num]
            assert main_page.check_answer(num) == ANSWERS[num]
