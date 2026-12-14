from rich import print
from rich.panel import Panel

#Crie a classe produto onde podemos cadastrar Nome e preço. Crie tambem um método que mostre uma etiqueta de preço do prduto.

class Produto():
    # Método especial (inicializador): roda sozinho ao criar o objeto
    def __init__(self, produto, valor):
        self.produto = produto
        self.valor = valor
        
    # Método especial: define o que aparece no print(objeto)
    def __str__(self):
         return f"Cadastro atualizado: {self.produto}, valor R${self.valor:.2f}"
    
    # Método comum (personalizado): ação que precisa ser chamada 
    def etiqueta(self):
        conteudo = f"Produto: {self.produto} | Valor: R${self.valor}"
        painel = Panel(conteudo, title="Produto", expand=False)
        print(painel)
         
#------------------------------------------------------------------    

# Instanciação / criação do objeto
cat1 = Produto(produto="Macarrão", valor=5.0)
print(cat1)
# Chamada do método __str__ via print()
cat1.etiqueta()

cat2 = Produto(produto="Feijao", valor=12.80)
cat2.etiqueta()