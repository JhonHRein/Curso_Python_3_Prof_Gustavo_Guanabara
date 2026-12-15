from rich import print
import time

#Crie a classe Livro, que vaiu simular a passagem de paginas de um livro, considerando tambem se o usuario chegou ao fim da leitura.

class Livro():
    def __init__(self, titulo, paginas):
        self.titulo = titulo
        self.total_paginas = paginas
        self.pagina_atual = 1
        
        print(f"Você acabou de abrir o livro [red]{self.titulo}[/] que tem [green]{self.total_paginas} paginas[/] no total. Voce agora esta na [yellow]{self.pagina_atual}[/]")
   
    def avancar_pagina(self, qtd = 1):
        cont = 0
        for pg in range(0, qtd, 1):
            if not self.fim_do_livro():
                self.pagina_atual += 1
                print(f"Pag{self.pagina_atual} ", end='')
                time.sleep(0.2)
                cont += 1
        print(f"Voce avançou {cont} paginas e agora esta na página {self.pagina_atual}")
        if self.fim_do_livro():
            print(f"[Orange]Voce chegou ao final do livro:[/] {self.titulo}")
            
    def fim_do_livro(self):
       return True if self.pagina_atual == self.total_paginas else False

           
         
       


l1 = Livro(titulo="10 Coisas que aprendi", paginas=10)
#print(l1)
l1.avancar_pagina(8)

