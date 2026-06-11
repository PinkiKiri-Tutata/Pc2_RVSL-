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

# Se define la clase llamada calculadora

class Calculadora():
    
    # Metodoo: Constructor __init__
    def __init__(self, num1, num2):
        # Atributos
        self._num1 = num1  
        self._num2 = num2  
        
    # Metodoo: suma, realiza la adición de los atributos numéricos
    def suma(self):
        resultado = self._num1 + self._num2  # Suma los dos números
        print(f"El resultado de la suma es: {self._num1} + {self._num2} = {resultado}")
        
    # Metodoo: resta, realiza la sustracción de los atributos numéricos
    def resta(self):
        resultado = self._num1 - self._num2  # Resta los dos números
        print(f"El resultado de la resta es: {self._num1} - {self._num2} = {resultado}")
        
    # Metodoo: division, realiza el cociente entero de los atributos numéricos
    def division(self):
        resultado = self._num1 // self._num2  # División entera
        print(f"El resultado de la división es: {self._num1} // {self._num2} = {resultado}")
        
    # Metodoo: multiplicacion, realiza el producto de los atributos numéricos
    def multiplicacion(self):
        resultado = self._num1 * self._num2  # Multiplica los dos números
        print(f"El resultado de la multiplicación es: {self._num1} * {self._num2} = {resultado}")

print(Fore.MAGENTA)
# Crear objetos con valores numéricos distintos a la muestra original y operar
operacion_suma = Calculadora(50, 15)
operacion_suma.suma()

operacion_resta = Calculadora(100, 45)
operacion_resta.resta()

operacion_div = Calculadora(80, 4)
operacion_div.division()

operacion_mult = Calculadora(12, 6)
operacion_mult.multiplicacion()