from rich import print
from rich.table import Table

tabela = Table(title="Tabela de Preços", style="red")

tabela.add_column("Nome")
tabela.add_column("Preço")

tabela.add_row("Lapis", "R$1,50")
tabela.add_row("Borraca", "R$3,50")
tabela.add_row("Caderno", "R$15,00")
tabela.add_row("Estojo", "R$11,50")

print(tabela)