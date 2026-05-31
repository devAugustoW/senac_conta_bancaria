class Conta:
    def __init__(self):
        self.saldo = 0

    def depositar(self, valor: int) -> None:
        if valor < 0:
            raise ValueError("valor negativo invalido")
        self.saldo += valor

    def sacar(self, valor: int) -> None:
        if valor > self.saldo:
            raise ValueError("saldo insuficiente")
        self.saldo -= valor

    def transferir(self, destino: "Conta", valor: int) -> None:
        self.sacar(valor)
        destino.depositar(valor)