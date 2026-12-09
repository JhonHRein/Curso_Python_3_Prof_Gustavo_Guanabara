class Gafanhoto:
    def __init__(self, nome, idade):
        """_summary_

        Args:Doc string
            nome (_type_): _description_
            idade (_type_): _description_
        """
        #atributos de instancia
        self.nome = nome
        self.idade = idade
    
    
    #Métodos de Instancia
    def aniversário(self):
        self.idade = self.idade + 1
    
    def mensagem(self):
        return f"{self.nome} é Gafanhoto(a) e tem {self.idade} anos de idade."
        
        
#DECLARAÇAO DE OBJETO
g1 = Gafanhoto(nome="Maria", idade=17)

print(g1.mensagem())