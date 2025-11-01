"""
Frequency Page Object - Página de seleção de frequência
"""

from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class FrequencyPage(BasePage):
    """Page Object para a página de seleção de frequência"""
    
    # Opções de frequência
    FREQUENCY_QUINZENAL = "Quinzenal"
    FREQUENCY_MENSAL = "Mensal"
    
    def __init__(self, page: Page):
        super().__init__(page)
    
    def verify_page_loaded(self) -> None:
        """Verifica se a página de frequência foi carregada"""
        expect(self.page.get_by_text("Frequência da Entrega")).to_be_visible()
        expect(self.page.get_by_text("Com que frequência você quer receber seus produtos?")).to_be_visible()
    
    def verify_frequency_options(self) -> None:
        """Verifica se as opções de frequência estão disponíveis"""
        expect(self.page.get_by_role("radio", name="Quinzenal A cada 15 dias")).to_be_visible()
        expect(self.page.get_by_role("radio", name="Mensal A cada 30 dias")).to_be_visible()
    
    def select_frequency(self, frequency: str) -> None:
        """
        Seleciona uma frequência específica
        
        Args:
            frequency: Nome da frequência (Quinzenal ou Mensal)
        """
        if frequency == self.FREQUENCY_MENSAL:
            self.page.get_by_role("radio", name="Mensal A cada 30 dias").click()
        elif frequency == self.FREQUENCY_QUINZENAL:
            self.page.get_by_role("radio", name="Quinzenal A cada 15 dias").click()
        else:
            raise ValueError(f"Frequência '{frequency}' não encontrada")
    
    def verify_frequency_selected(self, frequency: str) -> None:
        """
        Verifica se uma frequência está selecionada
        
        Args:
            frequency: Nome da frequência (Quinzenal ou Mensal)
        """
        if frequency == self.FREQUENCY_MENSAL:
            expect(self.page.get_by_role("radio", name="Mensal A cada 30 dias")).to_be_checked()
        elif frequency == self.FREQUENCY_QUINZENAL:
            expect(self.page.get_by_role("radio", name="Quinzenal A cada 15 dias")).to_be_checked()
    
    def click_next(self) -> None:
        """Clica no botão 'Avançar'"""
        self.page.get_by_role("button", name="Avançar").click()

