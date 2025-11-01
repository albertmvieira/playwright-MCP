"""
Payment Page Object - Página de pagamento
"""

from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class PaymentPage(BasePage):
    """Page Object para a página de pagamento"""
    
    # Campos do formulário de pagamento
    FIELD_NUMERO_CARTAO = "Número do Cartão"
    FIELD_NOME_CARTAO = "Nome no Cartão"
    FIELD_VALIDADE = "Validade"
    FIELD_CVV = "CVV"
    FIELD_CPF = "CPF do Titular"
    
    def __init__(self, page: Page):
        super().__init__(page)
    
    def verify_page_loaded(self) -> None:
        """Verifica se a página de pagamento foi carregada"""
        expect(self.page.get_by_text("Pagamento seguro e criptografado")).to_be_visible()
        expect(self.page.get_by_text("Resumo do Pedido")).to_be_visible()
    
    def verify_order_summary(self, plan_name: str, frequency: str, total: str) -> None:
        """
        Verifica o resumo do pedido
        
        Args:
            plan_name: Nome do plano
            frequency: Frequência
            total: Valor total
        """
        expect(self.page.get_by_text(f"Plano {plan_name}")).to_be_visible()
        expect(self.page.get_by_text(frequency)).to_be_visible()
        expect(self.page.get_by_text(total)).to_be_visible()
    
    def fill_payment_data(self, numero: str, nome: str, validade: str, cvv: str, cpf: str) -> None:
        """
        Preenche os dados do cartão de crédito
        
        Args:
            numero: Número do cartão
            nome: Nome no cartão
            validade: Validade (MM/AA)
            cvv: CVV
            cpf: CPF do titular
        """
        self.page.get_by_role("textbox", name=self.FIELD_NUMERO_CARTAO).fill(numero)
        self.page.get_by_role("textbox", name=self.FIELD_NOME_CARTAO).fill(nome)
        self.page.get_by_role("textbox", name=self.FIELD_VALIDADE).fill(validade)
        self.page.get_by_role("textbox", name=self.FIELD_CVV).fill(cvv)
        self.page.get_by_role("textbox", name=self.FIELD_CPF).fill(cpf)
    
    def submit_payment(self) -> None:
        """Submete o pagamento"""
        self.page.get_by_role("button", name="Finalizar Assinatura").click()
    
    def verify_processing(self) -> None:
        """Verifica se o pagamento está sendo processado"""
        expect(self.page.get_by_role("button", name="Processando...")).to_be_visible()
        expect(self.page.get_by_role("button", name="Processando...")).to_be_disabled()

