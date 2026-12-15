from rich import print
from rich.panel import Panel

#Crie a classe Livro, que vaiu simular a passagem de paginas de um livro, considerando tambem se o usuario chegou ao fim da leitura.

class Livro():
    def __init__(self, titulo, paginas):
        self.titulo = titulo
        self.paginas = paginas
        
    
    def avancar_paginas(self):
        pag1 = 1
        
    
    def __str__(self):
         
        texto = f"Você acabou de abrir o livro [red]{self.titulo}[/] que tem [green]{self.paginas} paginas[/] no total. Voce agora esta na [yellow]página 1[/]"
        
        return Panel(texto, title="Resumo de leitura", borderstyle="White") 


l1 = Livro(titulo="10 Coisas que aprendi", paginas=20)
print(l1.avancar_paginas)
