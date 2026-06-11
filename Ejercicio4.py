# Raymundo Valentino Solorzano larios

import random
import pyfiglet
from colorama import init, Fore, Style
from rich.console import Console

init()
colores = [Fore.CYAN, Fore.GREEN, Fore.YELLOW, Fore.MAGENTA, Fore.BLUE, Fore.RED]
color_aleatorio = random.choice(colores)

titulo = pyfiglet.figlet_format("Raymundo")
print(color_aleatorio + titulo + Style.RESET_ALL)
console = Console()

# Se define la clase llamada Fabrica

class Fabrica():
    
    # Metodoo: Constructor __init__
    def __init__(self, llantas, color, precio):
        # Atributos
        self._llantas = llantas 
        self._color = color      
        self._precio = precio   
        
# Se define la clase llamada derivada moto
class Moto(Fabrica):
    
    # Metodoo: cantidad, imprime en formato estructurado las propiedades heredadas del objeto Moto
    def cantidad(self):
        print("La cantidad de llantas: {}\nEl color es: {}\nEl precio es: {}".format(
            self._llantas, self._color, self._precio))

# Se define la clase llamada derivada carro
class Carro(Fabrica):
    
    # Metodoo: cantidad, imprime en formato estructurado las propiedades heredadas del objeto Carro
    def cantidad(self):
        print("La cantidad de llantas: {}\nEl color es: {}\nEl precio es: {}".format(
            self._llantas, self._color, self._precio))

print(Fore.MAGENTA)
# Instanciación y uso del objeto de la clase Moto
print("OBJETO = moto")
moto = Moto(2, "Gris", "Q.200")
moto.cantidad()

print("-" * 30)

# Instanciación y uso del objeto de la clase Carro
print("OBJETO = carro")
carro = Carro(4, "Negro", "Q.600")
carro.cantidad()