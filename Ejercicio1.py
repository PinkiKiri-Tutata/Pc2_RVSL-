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

# Se define la clase llamada estudiante

class Estudiante():
    
    # Metodoo: Constructor __init__ para inicializa el objeto
    def __init__(self, nombre, nota):
        # ATRIBUTOS de la clase
        self.nombre = nombre  
        self.nota = nota      
        
    # Metodoo: imprimir, muestra en pantalla los datos básicos del estudiante
    def imprimir(self):
        print(f"Nombre: {self.nombre} \nNota: {self.nota}")
        
    # Metodoo: resultados, evalúa la nota y determina si aprobó o reprobó
    def resultados(self):
        if self.nota >= 60:
            print("¡Has APROBADO!")
        else:
            print("¡Has REPROBADO!")
print(Fore.CYAN)
# Creación de un objeto Estudiante 
estudiante1 = Estudiante("Valentino", 75)

# Llamar metodos del objeto creado
estudiante1.imprimir()
estudiante1.resultados()