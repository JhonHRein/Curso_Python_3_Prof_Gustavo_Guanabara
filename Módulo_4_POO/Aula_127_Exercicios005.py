from rich import inspect, print
from rich.panel import Panel

#Crie a classe gamer, onde podemos cadastrar (nome, nick e os jogos favoritos) de uma pessoa, crie tbm um metodo que permita mostrar a ficha desse gamer.


class Gamer():
    def __init__(self, nome, nick):
        self.nome = nome
        self.nick = nick
        self.favoritos = list()
    
    def add_favoritos(self, game):
        self.favoritos.append(game)
    
    def ficha(self):
        conteudo = f"Nome real: {self.nome}"
        conteudo += f"\nJogos favoritos: "
        for num, game in enumerate(self.favoritos):
            conteudo += f"\n- {game} "
        painel = Panel(conteudo, title=f"Jogador: <{self.nick}>")
        print(painel)

j1 = Gamer(nome="Fabricio da Silva", nick="Detonator2025")
j1.add_favoritos("Mario Broz")
j1.add_favoritos("Sonic")
j1.add_favoritos("Fortnite")
j1.ficha()

