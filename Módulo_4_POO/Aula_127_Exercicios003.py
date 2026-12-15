from rich import print
from rich.panel import Panel

#Crie a classe Churrasco, onde seja possivel informar quantas pessoas vao participar e mostre quanto de carne deve ser comprado, o custo total do churrasco e o preço por pessoa.
class Churrasco():
    def __init__(self, titulo, quant, preco, consumo):
        self.titulo = titulo
        self.quant = quant
        self.preco = preco
        self.consumo = consumo
    
    def analisar(self):        
        cpp = self.quant * self.consumo
        custo_total = cpp * self.preco
        if self.quant > 0:
            custo_p_pessoa = custo_total / self.quant
        else:
            custo_p_pessoa = 0
        
        texto = f"Analisando o [blue]{self.titulo}[/] com [blue]{self.quant}[/] convidados, cada participante comerá [red]{self.consumo}kg[/], cada kg custa [green]R${self.preco:.2f}[/], recomendo comprar [green]{cpp}kg[/] de carne. O custo total será de [green]R${custo_total:.2f},[/] cada pessoa pagará [green]R${custo_p_pessoa:.2f}[/] para participar."
        
        return Panel(texto, title="Resumo do Churrasco", border_style="yellow")


c1 = Churrasco(titulo="Churrasco dos amigos", quant=16, preco=82.40, consumo=0.4)
print(c1.analisar())


#Considere:
#Consumo padrao : 400g por pessoa
#Preço: R$82,40 kg da carne