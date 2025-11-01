"""
Confirmation Page Object - Página de confirmação
"""

from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class ConfirmationPage(BasePage):
    """Page Object para a página de confirmação da assinatura"""
    
    def __init__(self, page: Page):
        super().__init__(page)
    
    def verify_confirmation(self, nome: str) -> None:
        """
        Verifica a confirmação da assinatura
        
        Args:
            nome: Nome do usuário
        """
        expect(self.page.get_by_role("heading", name="Assinatura confirmada!")).to_be_visible()
        expect(self.page.get_by_text(f"Parabéns, {nome}! Seu BabyRefil está a caminho.")).to_be_visible()
    
    def verify_order_details(self, plan_name: str, frequency: str) -> None:
        """
        Verifica os detalhes do pedido
        
        Args:
            plan_name: Nome do plano
            frequency: Frequência
        """
        expect(self.page.get_by_text("Resumo do seu pedido")).to_be_visible()
        expect(self.page.get_by_text(f"Plano {plan_name}")).to_be_visible()
        expect(self.page.get_by_text(frequency)).to_be_visible()
    
    def verify_delivery_address(self, address_line1: str, address_line2: str) -> None:
        """
        Verifica o endereço de entrega
        
        Args:
            address_line1: Primeira linha do endereço
            address_line2: Segunda linha do endereço
        """
        expect(self.page.get_by_text(address_line1)).to_be_visible()
        expect(self.page.get_by_text(address_line2)).to_be_visible()
    
    def verify_next_delivery(self) -> None:
        """Verifica se a próxima entrega é exibida"""
        expect(self.page.get_by_role("heading", name="Próxima Entrega")).to_be_visible()
    
    def verify_order_number(self) -> None:
        """Verifica se o número do pedido está presente no formato correto"""
        pedido_element = self.page.get_by_text("Pedido nº")
        expect(pedido_element).to_be_visible()
        expect(pedido_element).to_contain_text("BR")
        expect(pedido_element).to_contain_text("Pedido nº")
    
    def click_back_to_home(self) -> None:
        """Clica no botão para voltar ao início"""
        expect(self.page.get_by_role("link", name="Voltar para o início")).to_be_visible()

