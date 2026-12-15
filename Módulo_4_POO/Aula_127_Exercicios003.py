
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
        custo_p_pessoa = custo_total / self.quant
        
        return f"Analisando o {self.titulo} com {self.quant} convidados cada participante comerá 0.4kg e cada kg custa R$82,40 recomendo comprar {cpp}kg de carne. O custo total será de {custo_total}, cada pessoa pagará {custo_p_pessoa} para participar."
        


c1 = Churrasco(titulo="Churrasco dos amigos", quant=16, preco=82.40, consumo=0.4)
c1.analisar()


#Considere:
#Consumo padrao : 400g por pessoa
#Preço: R$82,40 kg da carne