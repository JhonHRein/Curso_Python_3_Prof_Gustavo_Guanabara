from rich import print

#Crie a classe produto onde podemos cadastrar Nome e preço. Crie tambem um método que mostre uma etiqueta de preço do prduto.

class Produto():
    def __init__(self, produto, valor):
        self.produto = produto
        self.valor = valor
    
    def etiqueta(self):
         return f"Cadastro atualizado: {self.produto}, valor R${self.valor:.2f}"
         
    




#Metodo
cat1 = Produto(produto="Macarrão", valor=5.0)
print(cat1.etiqueta())

cat2 = Produto(produto="Feijao", valor=12.80)
print(cat2.etiqueta())