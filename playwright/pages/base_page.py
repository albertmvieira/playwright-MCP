"""
Base Page Object - Classe base para todas as páginas
"""

from playwright.sync_api import Page, expect


class BasePage:
    """Classe base para todas as páginas do site"""
    
    def __init__(self, page: Page):
        self.page = page
    
    def navigate_to(self, url: str) -> None:
        """Navega para uma URL"""
        self.page.goto(url)
    
    def get_title(self) -> str:
        """Retorna o título da página"""
        return self.page.title()
    
    def verify_url(self, expected_url: str) -> None:
        """Verifica se a URL está correta"""
        expect(self.page).to_have_url(expected_url)
    
    def click_element(self, locator, name: str = None) -> None:
        """Clica em um elemento"""
        if locator:
            locator.click()
    
    def fill_textbox(self, locator, text: str) -> None:
        """Preenche um campo de texto"""
        if locator:
            locator.fill(text)
    
    def verify_visible(self, locator) -> None:
        """Verifica se um elemento está visível"""
        if locator:
            expect(locator).to_be_visible()

