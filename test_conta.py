import pytest
from conta import Conta

def test_deposito_valido_aumenta_saldo():
    c = Conta()
    c.depositar(100)
    assert c.saldo == 100

def test_deposito_negativo_invalido():
    c = Conta()
    with pytest.raises(ValueError):
        c.depositar(-10)

def test_saque_maior_que_saldo_invalido():
    c = Conta()
    c.depositar(50)
    with pytest.raises(ValueError):
        c.sacar(60)

def test_saque_valido_diminui_saldo():
    c = Conta()
    c.depositar(80)
    c.sacar(30)
    assert c.saldo == 50

def test_transferencia_entre_contas():
    a = Conta()
    b = Conta()
    a.depositar(200)

    a.transferir(b, 70)

    assert a.saldo == 130
    assert b.saldo == 70

def test_transferencia_valor_negativo_invalido():
    a = Conta()
    b = Conta()
    with pytest.raises(ValueError):
        a.transferir(b, -1)

def test_transferencia_sem_saldo_invalida():
    a = Conta()