from rich import print
from rich import inspect


class ContaBancaria:
    '''
    Cria uma conta bancaria e permite fazer saques e depositos
    '''
    def __init__(self, id, nome, saldo):
        self.id = id 
        self.titular = nome 
        self.saldo = saldo
        print(f"Conta {self.id} criada com sucesso. Saldo atual de R${self.saldo:.2f}")
    
    def __str__(self):
        return f"A conta nº: {self.id} do Titular: {self.titular}, tem o saldo de: R${self.saldo:.2f} reais"
        
    #Métodos de Função
    def deposito(self, valor):
        self.saldo = self.saldo + valor
        print(f"Depósito de R${valor:.2f} autorizado na conta: {self.id:.2f}")
        
    def sacar(self, valor):
        if valor > self.saldo:
            print(f"Saque negado de R${valor:.2f} na conta {self.id}: SALDO INSUFICIENTE")
        else:
            self.saldo = self.saldo - valor
            print(f"Saque realizado de R${valor:.2f} autorizado na conta {self.id:.2f}")
            


#Codigo
c1 = ContaBancaria(id=112, nome="Jhon Rein", saldo=1200)
c1.sacar(900)
print(c1)

c = ContaBancaria(id=111, nome="José", saldo=7800)
inspect(c)

#inspect, deixa entender melhor e visualizar o conteduo melhor no terminal.
