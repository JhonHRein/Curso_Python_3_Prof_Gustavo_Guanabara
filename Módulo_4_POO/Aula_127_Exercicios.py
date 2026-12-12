class Funcionario():
    def __init__(self, nome, setor, cargo):
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    def apresentacao(self):
        return f"Olá, eu sou {self.nome} e sou {self.cargo} do setor de {self.setor} da empresa Log."





c1 = Funcionario(nome="MARIA", setor="Administracao", cargo="Diretora")
print(c1.apresentacao())

c2 = Funcionario(nome="Pedro", setor="T.I", cargo="Programador")
print(c2.apresentacao())