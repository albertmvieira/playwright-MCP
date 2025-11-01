"""
Error Handling Mixin - Reutilizável para tratamento de erros
"""

from playwright.sync_api import Page, expect


class ErrorHandlingMixin:
    """Mixin para tratamento de mensagens de erro"""
    
    def __init__(self, page: Page):
        self.page = page
    
    def verify_payment_error(self, expected_error_message: str) -> None:
        """
        Verifica se a mensagem de erro de pagamento é exibida
        
        Args:
            expected_error_message: Mensagem de erro esperada
        """
        # Usa primeiro() para pegar o primeiro elemento com o texto
        expect(self.page.get_by_text(expected_error_message).first).to_be_visible()
    
    def verify_still_on_payment_page(self) -> None:
        """Verifica se o usuário ainda está na tela de pagamento"""
        expect(self.page.get_by_text("Pagamento seguro e criptografado")).to_be_visible()

