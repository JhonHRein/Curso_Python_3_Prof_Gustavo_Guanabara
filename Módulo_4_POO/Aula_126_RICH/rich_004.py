from rich.traceback import install
install()

#from rich.traceback import install
#install()
# Essa chamada do traceback, ele monitora todo erro apontada no terminal de uma forma mais visual.

def divisao(x,y):
    return x / y

print(divisao(x=50, y=0))