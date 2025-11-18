import pytest
import allure
from pages.main_page import MainPage


@allure.feature("Главная страница")
class TestMainPage:

    @pytest.fixture(autouse=True)
    def setup(self, page):
        self.page = page
        self.main_page = MainPage(page)
        self.main_page.goto()

    @allure.title("Переход в раздел 'О нас'")
    def test_about_navigation(self):
        self.main_page.click_about()
        assert "#about" in self.main_page.get_current_url()

    @allure.title("Переход в раздел 'Контакты'")
    def test_contacts_navigation(self):
        self.main_page.click_contacts()
        assert "#contact" in self.main_page.get_current_url()

    @allure.title("Переход в раздел 'Услуги'")
    def test_services_navigation(self):
        self.main_page.click_services()
        assert "#services" in self.main_page.get_current_url()

    @allure.title("Проверка доступности всех разделов")
    def test_pages_accessibility(self):
        pages = [
            ("about", "О нас"),
            ("services", "Услуги"),
            ("contacts", "Контакты")
        ]

        for page_id, page_name in pages:
            with allure.step(f"Проверка раздела '{page_name}'"):
                self.main_page.goto()

                if page_id == "about":
                    self.main_page.click_about()
                    assert "#about" in self.main_page.get_current_url()
                elif page_id == "services":
                    self.main_page.click_services()
                    assert "#services" in self.main_page.get_current_url()
                elif page_id == "contacts":
                    self.main_page.click_contacts()
                    assert "#contact" in self.main_page.get_current_url()