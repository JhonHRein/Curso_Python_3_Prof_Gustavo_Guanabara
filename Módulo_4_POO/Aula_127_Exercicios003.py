#Crie a classe Churrasco, onde seja possivel informar quantas pessoas vao participar e mostre quanto de carne deve ser comprado, o custo total do churrasco e o preço por pessoa.
class Churrasco():
    def __init__(self, titulo, quant):
        self.titulo = titulo
        self.quant = quant
    
    def analisar(self):
        return f"Analisando o {self.titulo} com {self.quant} convidados cada participante comerá 0.4kg e cada kg custa R$82,40 recomendo comprar {} de carne. O custo total será de {}, cada pessoa pagará {} para participar."
        


c1 = Churrasco(titulo="Quantidade dos Amigos", quant=15)
c1.analisar()
print(c1)

#Considere:
#Consumo padrao : 400g por pessoa
#Preço: R$82,40 kg da carne