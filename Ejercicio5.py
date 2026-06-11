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

# Se define la clase llamada Marino

class Marino():
    
    # Atributos: En esta clase base no se definieron atributos 
    
    # metodo: hablar, Comportamiento general por defecto de la clase superior
    def hablar(self):
        print("Hola soy un animal marino!")

# Se define la clase derivada llamada Pulpo

class Pulpo(Marino):
    
    # metodo: hablar
    def hablar(self):
        print("Hola soy un pulpo!")

# Se define la clase derivada llamada Foca

class Foca(Marino):
    
    # metodo: hablar 
    def hablar(self, mensaje):
        # Atributo dinámico creado en el metodo
        self.mensaje = mensaje  
        print(mensaje)

print(Fore.CYAN)
# Instancia de la clase principal Marino
marino = Marino()
marino.hablar()

# Instancia de la clase derivada Pulpo 
pulpo = Pulpo()
pulpo.hablar()

# Instancia de la clase derivada Foca 
foca = Foca()
foca.hablar("Hola soy una foca!")