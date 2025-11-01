"""
CT001: Adesão de Assinatura com Sucesso (Fluxo Completo)

Objetivo: Validar o fluxo de adesão bem-sucedido, desde a seleção do plano 
até a confirmação do pagamento.

Pré-condições:
1. Usuário possui os dados do cartão Válido (Visa)
2. Usuário possui dados pessoais e de endereço válidos
"""

import pytest
import sys
from pathlib import Path
from playwright.sync_api import Page

# Adiciona o diretório playwright ao path para imports
playwright_dir = Path(__file__).parent.parent
if str(playwright_dir) not in sys.path:
    sys.path.insert(0, str(playwright_dir))

# Imports das Page Objects
from pages.home_page import HomePage
from pages.plan_selection_page import PlanSelectionPage
from pages.frequency_page import FrequencyPage
from pages.personal_data_page import PersonalDataPage
from pages.payment_page import PaymentPage
from pages.confirmation_page import ConfirmationPage

# Imports dos dados de teste
from data.test_data import CT001_SUCCESS_DATA


class TestCT001SubscriptionSuccess:
    """Teste CT001 - Adesão de Assinatura com Sucesso usando Page Object Model"""

    @pytest.fixture(autouse=True)
    def setup(self, page: Page):
        """
        Setup inicial para cada teste - executa antes de cada teste
        
        Configura as Page Objects e navega para a página inicial
        """
        self.home_page = HomePage(page)
        self.plan_selection_page = PlanSelectionPage(page)
        self.frequency_page = FrequencyPage(page)
        self.personal_data_page = PersonalDataPage(page)
        self.payment_page = PaymentPage(page)
        self.confirmation_page = ConfirmationPage(page)
        
        # Navega para a página inicial
        self.home_page.navigate_to_home()
        self.home_page.verify_home_loaded()

    def test_ct001_subscription_success_flow(self, page: Page):
        """
        CT001: Adesão de Assinatura com Sucesso (Fluxo Completo)
        
        Valida o fluxo completo de adesão bem-sucedido usando Page Object Model:
        1. Seleção do plano Essencial
        2. Seleção da recorrência mensal
        3. Preenchimento de dados pessoais e endereço
        4. Pagamento com cartão Visa válido
        5. Confirmação da assinatura
        """
        
        # Dados de teste
        data = CT001_SUCCESS_DATA
        
        # Passo 1: Clicar no botão "Assinar Agora" e verificar redirecionamento
        self.home_page.click_subscribe_button()
        self.plan_selection_page.verify_page_loaded()
        
        # Verificar exibição dos planos disponíveis
        self.plan_selection_page.verify_plans_available()
        
        # Passo 2: Selecionar plano Essencial
        self.plan_selection_page.select_plan(data.plan_name)
        
        # Verificar avanço para etapa de recorrência
        self.frequency_page.verify_page_loaded()
        self.frequency_page.verify_frequency_options()
        
        # Passo 3: Verificar recorrência mensal (já selecionada por padrão)
        self.frequency_page.verify_frequency_selected(data.frequency)
        
        # Avançar para etapa de dados
        self.frequency_page.click_next()
        
        # Verificar avanço para etapa de dados pessoais
        self.personal_data_page.verify_page_loaded()
        self.personal_data_page.verify_sections()
        
        # Passo 4: Preencher dados pessoais
        self.personal_data_page.fill_personal_data(
            nome=data.personal_data.nome_completo,
            email=data.personal_data.email,
            telefone=data.personal_data.telefone
        )
        
        # Preencher dados do bebê
        self.personal_data_page.fill_baby_data(
            nome_bebe=data.baby_data.nome,
            idade_bebe=data.baby_data.idade
        )
        
        # Preencher endereço usando CEP
        self.personal_data_page.fill_address_by_cep(
            cep=data.address.cep,
            numero=data.address.numero,
            complemento=data.address.complemento
        )
        
        # Verificar preenchimento automático do endereço
        self.personal_data_page.verify_address_auto_filled(
            rua=data.address.rua,
            bairro=data.address.bairro,
            cidade=data.address.cidade,
            estado=data.address.estado
        )
        
        # Avançar para etapa de pagamento
        self.personal_data_page.click_next()
        
        # Verificar avanço para etapa de pagamento
        self.payment_page.verify_page_loaded()
        
        # Verificar resumo do pedido
        self.payment_page.verify_order_summary(
            plan_name=data.plan_name,
            frequency=data.frequency,
            total=data.expected_total
        )
        
        # Passo 5: Preencher dados do cartão Visa válido
        self.payment_page.fill_payment_data(
            numero=data.payment.numero_cartao,
            nome=data.payment.nome_cartao,
            validade=data.payment.validade,
            cvv=data.payment.cvv,
            cpf=data.payment.cpf
        )
        
        # Passo 6: Submeter pagamento
        self.payment_page.submit_payment()
        
        # Verificar processamento do pagamento
        self.payment_page.verify_processing()
        
        # Aguardar confirmação da assinatura
        self.confirmation_page.verify_confirmation(nome=data.personal_data.nome_completo.split()[0])
        
        # Verificar resumo do pedido na confirmação
        self.confirmation_page.verify_order_details(
            plan_name=data.plan_name,
            frequency=data.frequency
        )
        
        # Verificar endereço de entrega
        self.confirmation_page.verify_delivery_address(
            address_line1=data.address.full_address_line1,
            address_line2=data.address.full_address_line2
        )
        
        # Verificar próxima entrega
        self.confirmation_page.verify_next_delivery()
        
        # Verificar número do pedido no formato correto (BR + números)
        self.confirmation_page.verify_order_number()
        
        # Verificar botão para voltar ao início
        self.confirmation_page.click_back_to_home()
