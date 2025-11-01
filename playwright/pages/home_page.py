"""
Home Page Object - Página inicial do BabyRefil
"""

from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class HomePage(BasePage):
    """Page Object para a página inicial"""
    
    # URLs
    HOME_URL = "https://babyrefil.vercel.app"
    
    def __init__(self, page: Page):
        super().__init__(page)
    
    def navigate_to_home(self) -> None:
        """Navega para a página inicial"""
        self.navigate_to(self.HOME_URL)
    
    def click_subscribe_button(self) -> None:
        """Clica no botão 'Assinar Agora'"""
        self.page.get_by_role("link", name="Assinar Agora").first.click()
    
    def verify_home_loaded(self) -> None:
        """Verifica se a página inicial foi carregada"""
        expect(self.page.get_by_role("heading", name="Fraldas e cuidados na sua porta.")).to_be_visible()

