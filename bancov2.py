import textwrap
from abc import ABC, abstractmethod
from datetime import datetime

# ========================== CLIENTES ==========================
class Cliente:
    def __init__(self, endereco: str):
        self.endereco = endereco
        self.contas = []

    def adicionar_conta(self, conta):
        self.contas.append(conta)

    def executar_transacao(self, conta, transacao):
        transacao.processar(conta)


class PessoaFisica(Cliente):
    def __init__(self, nome: str, nascimento: str, cpf: str, endereco: str):
        super().__init__(endereco)
        self.nome = nome
        self.nascimento = nascimento
        self.cpf = cpf


# ========================== CONTAS ==========================
class Conta:
    def __init__(self, numero: int, cliente: Cliente):
        self.numero = numero
        self.agencia = "0001"
        self._saldo = 0.0
        self.cliente = cliente
        self.historico = Historico()
        self.cliente.adicionar_conta(self)

    @classmethod
    def criar_conta(cls, cliente, numero):
        return cls(numero, cliente)

    @property
    def saldo(self):
        return self._saldo

    def sacar(self, valor: float) -> bool:
        if valor <= 0:
            print("\n@@@ Valor inválido para saque. @@@")
            return False
        if valor > self._saldo:
            print("\n@@@ Saldo insuficiente. @@@")
            return False
        self._saldo -= valor
        print("\n=== Saque efetuado com sucesso! ===")
        return True

    def depositar(self, valor: float) -> bool:
        if valor <= 0:
            print("\n@@@ Valor inválido para depósito. @@@")
            return False
        self._saldo += valor
        print("\n=== Depósito efetuado com sucesso! ===")
        return True


class ContaCorrente(Conta):
    def __init__(self, numero, cliente, limite=500.0, max_saques=3):
        super().__init__(numero, cliente)
        self.limite = limite
        self.max_saques = max_saques

    def sacar(self, valor: float) -> bool:
        saques_realizados = len([t for t in self.historico.transacoes if t["tipo"] == Saque.__name__])

        if valor > self.limite:
            print("\n@@@ Valor excede o limite da conta. @@@")
            return False
        if saques_realizados >= self.max_saques:
            print("\n@@@ Número máximo de saques atingido. @@@")
            return False
        return super().sacar(valor)

    def __str__(self):
        return f"Agência: {self.agencia}\nConta: {self.numero}\nTitular: {self.cliente.nome}"


# ========================== HISTÓRICO ==========================
class Historico:
    def __init__(self):
        self.transacoes = []

    def registrar_transacao(self, transacao):
        self.transacoes.append({
            "tipo": transacao.__class__.__name__,
            "valor": transacao.valor,
            "data": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        })


# ========================== TRANSACOES ==========================
class Transacao(ABC):
    @property
    @abstractmethod
    def valor(self):
        pass

    @abstractmethod
    def processar(self, conta: Conta):
        pass


class Saque(Transacao):
    def __init__(self, valor: float):
        self._valor = valor

    @property
    def valor(self):
        return self._valor_
