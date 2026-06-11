# Prof. Christian
# Crear una clase Alumno con nombre y promedio en Python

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

# Se define la clase llamada Alumno
class Alumno:
    
    # Método constructor que se ejecuta automáticamente al crear un nuevo objeto
    def __init__(self, nombre, promedio):
        # Se crea un atributo llamado 'nombre' y se le asigna el valor recibido por parámetro
        self.nombre = nombre
        # Se crea un atributo llamado 'promedio' y se le asigna el valor recibido por parámetro
        self.promedio = promedio

    # Método para obtener el nombre del alumno (getter)
    def obtener_nombre(self):
        return self.nombre  # Devuelve el nombre almacenado en el atributo

    # Método para obtener el promedio del alumno (getter)
    def obtener_promedio(self):
        return self.promedio  # Devuelve el promedio almacenado

    # Método para modificar el promedio del alumno (setter)
    def cambiar_promedio(self, nuevo_promedio):
        self.promedio = nuevo_promedio  # Se actualiza el valor del atributo 'promedio'

# Se solicita al usuario que ingrese el nombre del alumno
nombre_ingresado = input("Ingrese el nombre del alumno: ")

# Se solicita al usuario que ingrese el promedio del alumno, convirtiéndolo a float
promedio_ingresado = float(input("Ingrese el promedio del alumno: "))

# Se crea un objeto de la clase Alumno con los datos ingresados por el usuario
alumno1 = Alumno(nombre_ingresado, promedio_ingresado)

print(Fore.CYAN)
# Se muestra el nombre del alumno usando el método obtener_nombre()
print("Nombre del alumno:", alumno1.obtener_nombre())

# Se muestra el promedio del alumno usando el método obtener_promedio()
print("Promedio del alumno:", alumno1.obtener_promedio())

# Se solicita un nuevo promedio al usuario para modificar el dato existente
nuevo_promedio = float(input("Ingrese un nuevo promedio para el alumno: "))

# Se llama al método cambiar_promedio para actualizar el promedio del alumno
alumno1.cambiar_promedio(nuevo_promedio)

# Se muestra el nuevo promedio actualizado
print("Nuevo promedio actualizado:", alumno1.obtener_promedio())

