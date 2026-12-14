from rich import print
from rich import inspect

class Funcionario():
    #Atributo de Classe
    empresa = "Logística Fire ROAD"
    
    def __init__(self, nome, setor, cargo):
        #Atributos de instância 
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    def apresentacao(self) -> str:
        return f"Olá, eu sou {self.nome} e sou [blue]{self.cargo}[/] do setor de {self.setor} da empresa {Funcionario.empresa}"





c1 = Funcionario(nome="MARIA", setor="Administracao", cargo="Diretora")
print(c1.apresentacao())

c2 = Funcionario(nome="Pedro", setor="T.I", cargo="Programador")
print(c2.apresentacao())