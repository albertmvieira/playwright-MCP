"""
Personal Data Page Object - Página de dados pessoais
"""

from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class PersonalDataPage(BasePage):
    """Page Object para a página de dados pessoais"""
    
    # Campos de formulário
    FIELD_NOME_COMPLETO = "Nome Completo"
    FIELD_EMAIL = "E-mail"
    FIELD_TELEFONE = "Telefone"
    FIELD_NOME_BEBE = "Nome do Bebê"
    FIELD_IDADE_BEBE = "Idade do Bebê"
    FIELD_CEP = "CEP"
    FIELD_NUMERO = "Número"
    FIELD_COMPLEMENTO = "Complemento (Opcional)"
    
    def __init__(self, page: Page):
        super().__init__(page)
    
    def verify_page_loaded(self) -> None:
        """Verifica se a página de dados foi carregada"""
        expect(self.page.get_by_text("Seus Dados")).to_be_visible()
        expect(self.page.get_by_text("Precisamos de algumas informações para criar sua assinatura.")).to_be_visible()
    
    def verify_sections(self) -> None:
        """Verifica se todas as seções estão presentes"""
        expect(self.page.get_by_role("heading", name="Dados Pessoais")).to_be_visible()
        expect(self.page.get_by_role("heading", name="Dados do Bebê")).to_be_visible()
        expect(self.page.get_by_role("heading", name="Endereço de Entrega")).to_be_visible()
    
    def fill_personal_data(self, nome: str, email: str, telefone: str) -> None:
        """
        Preenche os dados pessoais
        
        Args:
            nome: Nome completo
            email: E-mail
            telefone: Telefone
        """
        self.page.get_by_role("textbox", name=self.FIELD_NOME_COMPLETO).fill(nome)
        self.page.get_by_role("textbox", name=self.FIELD_EMAIL).fill(email)
        self.page.get_by_role("textbox", name=self.FIELD_TELEFONE).fill(telefone)
    
    def fill_baby_data(self, nome_bebe: str, idade_bebe: str) -> None:
        """
        Preenche os dados do bebê
        
        Args:
            nome_bebe: Nome do bebê
            idade_bebe: Idade do bebê (ex: "6-9 meses")
        """
        self.page.get_by_role("textbox", name=self.FIELD_NOME_BEBE).fill(nome_bebe)
        
        # Seleciona idade do bebê
        self.page.get_by_role("combobox", name=self.FIELD_IDADE_BEBE).click()
        self.page.get_by_role("option", name=idade_bebe).click()
    
    def fill_address_by_cep(self, cep: str, numero: str, complemento: str = None) -> None:
        """
        Preenche o endereço usando CEP
        
        Args:
            cep: CEP
            numero: Número do endereço
            complemento: Complemento (opcional)
        """
        # Preenche CEP e busca endereço
        self.page.get_by_role("textbox", name=self.FIELD_CEP).fill(cep)
        self.page.get_by_role("button", name="Buscar").click()
        
        # Preenche número e complemento
        self.page.get_by_role("textbox", name=self.FIELD_NUMERO).fill(numero)
        if complemento:
            self.page.get_by_role("textbox", name=self.FIELD_COMPLEMENTO).fill(complemento)
    
    def verify_address_auto_filled(self, rua: str, bairro: str, cidade: str, estado: str) -> None:
        """
        Verifica se o endereço foi preenchido automaticamente
        
        Args:
            rua: Nome da rua
            bairro: Bairro
            cidade: Cidade
            estado: Estado
        """
        expect(self.page.get_by_role("textbox", name="Rua")).to_have_value(rua)
        expect(self.page.get_by_role("textbox", name="Bairro")).to_have_value(bairro)
        expect(self.page.get_by_role("textbox", name="Cidade")).to_have_value(cidade)
        expect(self.page.get_by_role("textbox", name="Estado")).to_have_value(estado)
    
    def click_next(self) -> None:
        """Clica no botão 'Avançar'"""
        self.page.get_by_role("button", name="Avançar").click()

