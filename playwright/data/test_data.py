"""
Test Data - Dados de teste para os casos de teste
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class AddressData:
    """Dados de endereço"""
    cep: str
    rua: str
    numero: str
    complemento: Optional[str]
    bairro: str
    cidade: str
    estado: str
    
    @property
    def full_address_line1(self) -> str:
        """Primeira linha do endereço completo"""
        if self.complemento:
            return f"{self.rua}, {self.numero}, {self.complemento}"
        return f"{self.rua}, {self.numero}"
    
    @property
    def full_address_line2(self) -> str:
        """Segunda linha do endereço completo"""
        return f"{self.bairro}, {self.cidade} - {self.estado}, {self.cep}"


@dataclass
class PersonalData:
    """Dados pessoais"""
    nome_completo: str
    email: str
    telefone: str


@dataclass
class BabyData:
    """Dados do bebê"""
    nome: str
    idade: str


@dataclass
class PaymentData:
    """Dados de pagamento"""
    numero_cartao: str
    nome_cartao: str
    validade: str
    cvv: str
    cpf: str


@dataclass
class SubscriptionData:
    """Dados completos de assinatura"""
    plan_name: str
    frequency: str
    personal_data: PersonalData
    baby_data: BabyData
    address: AddressData
    payment: PaymentData
    expected_total: str


# Massa de dados CT001 - Adesão com Sucesso
CT001_SUCCESS_DATA = SubscriptionData(
    plan_name="Essencial",
    frequency="mensal",
    personal_data=PersonalData(
        nome_completo="João Silva",
        email="joao.silva@email.com",
        telefone="11999999999"
    ),
    baby_data=BabyData(
        nome="Maria Silva",
        idade="6-9 meses"
    ),
    address=AddressData(
        cep="04534-011",
        rua="Rua Joaquim Floriano",
        numero="1000",
        complemento="17o andar",
        bairro="Itaim Bibi",
        cidade="São Paulo",
        estado="SP"
    ),
    payment=PaymentData(
        numero_cartao="4242424242424242",
        nome_cartao="João Silva",
        validade="12/25",
        cvv="182",
        cpf="12345678901"
    ),
    expected_total="R$ 119,90/entrega"
)


# Massa de dados CT002 - Falha de Pagamento
CT002_FAILURE_DATA = SubscriptionData(
    plan_name="Essencial",
    frequency="mensal",
    personal_data=PersonalData(
        nome_completo="João Silva",
        email="joao.silva@email.com",
        telefone="11999999999"
    ),
    baby_data=BabyData(
        nome="Maria Silva",
        idade="6-9 meses"
    ),
    address=AddressData(
        cep="04534-011",
        rua="Rua Joaquim Floriano",
        numero="1000",
        complemento="17o andar",
        bairro="Itaim Bibi",
        cidade="São Paulo",
        estado="SP"
    ),
    payment=PaymentData(
        numero_cartao="5555555555554444",  # Cartão com saldo insuficiente
        nome_cartao="João Silva",
        validade="12/25",
        cvv="182",
        cpf="12345678901"
    ),
    expected_total="R$ 119,90/entrega"
)

