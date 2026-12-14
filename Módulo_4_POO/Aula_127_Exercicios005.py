#Crie a classe gamer, onde podemos cadastrar (nome, nick e os jogos favoritos) de uma pessoa, crie tbm um metodo que permita mostrar a ficha desse gamer.
class Gamer():
    def __init__(self, nome, nick):
        self.nome
        self.nick
        



j1 = Gamer(nome="Fabricio da Silva", nick="Detonator2025")
j1.add_favoritos("Mario Bros")
j1.add_favoritos("Sonic")
j1.add_favoritos("God of War")
j1.add_favoritos("Fortnite")
j1.ficha()