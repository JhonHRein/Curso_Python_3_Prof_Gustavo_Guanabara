class Gafanhoto:
    def __init__(self):
        #atributos de instancia
        self.nome = ""
        self.idade = 0
    
    
    #Métodos de Instancia
    def aniversário(self):
        self.idade = self.idade + 1
    
    def mensagem(self):
        return f"{self.nome} é Gafanhoto(a) e tem {self.idade} anos de idade."
        
        
#DECLARAÇAO DE OBJETO
g1 = Gafanhoto()
g1.nome = "Maria"
g1.idade = 17
print(g1.mensagem())