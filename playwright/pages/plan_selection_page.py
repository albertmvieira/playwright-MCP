"""
Plan Selection Page Object - Página de seleção de planos
"""

from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class PlanSelectionPage(BasePage):
    """Page Object para a página de seleção de planos"""
    
    # URLs
    SUBSCRIBE_URL = "https://babyrefil.vercel.app/subscribe"
    
    # Planos disponíveis
    PLAN_ESSENCIAL = "Essencial"
    PLAN_CONFORTO = "Conforto"
    PLAN_COMPLETO = "Completo"
    
    def __init__(self, page: Page):
        super().__init__(page)
    
    def verify_page_loaded(self) -> None:
        """Verifica se a página de planos foi carregada"""
        expect(self.page).to_have_url(self.SUBSCRIBE_URL)
        expect(self.page.get_by_role("heading", name="Escolha o seu plano")).to_be_visible()
    
    def verify_plans_available(self) -> None:
        """Verifica se todos os planos estão disponíveis"""
        expect(self.page.get_by_text(f"Plano {self.PLAN_ESSENCIAL}")).to_be_visible()
        expect(self.page.get_by_text(f"Plano {self.PLAN_CONFORTO}")).to_be_visible()
        expect(self.page.get_by_text(f"Plano {self.PLAN_COMPLETO}")).to_be_visible()
    
    def select_plan(self, plan_name: str) -> None:
        """
        Seleciona um plano específico
        
        Args:
            plan_name: Nome do plano (Essencial, Conforto ou Completo)
        """
        # Encontra todos os botões "Selecionar Plano"
        buttons = self.page.get_by_role("button", name="Selecionar Plano").all()
        
        # Seleciona o plano com base na posição
        if plan_name == self.PLAN_ESSENCIAL:
            buttons[0].click()
        elif plan_name == self.PLAN_CONFORTO:
            buttons[1].click()
        elif plan_name == self.PLAN_COMPLETO:
            buttons[2].click()
        else:
            raise ValueError(f"Plano '{plan_name}' não encontrado")

