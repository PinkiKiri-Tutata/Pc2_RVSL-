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

# Se define la clase llamada persona

class Persona:
    
    # Metodoo: Constructor __init__
    def __init__(self, n, e):
        # Atribbutos
        self.nombre = n  
        self.edad = e   
        
    # Metodoo, cumpleaños
    # Modifica el estado del atributo incrementando el valor numérico
    def cumpleaños(self):
        self.edad += 1  
        

# Se solicitan los datos del usuario por consola 
p = Persona(input("Ingrese su nombre: "), int(input("Ingrese su edad: ")))

# Llma dos veces al Metodos cumpleaños para sumar 2 años en total
p.cumpleaños()
p.cumpleaños()

print(Fore.CYAN)
# Muestra el resultado
print(f"{p.nombre} cumple {p.edad} años")