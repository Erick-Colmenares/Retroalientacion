#Titulo
#EACV
import pyfiglet
titulo = pyfiglet.figlet_format("Erick")

#Color
#EACV
from colorama import Fore, Back, Style, init
print(Fore.BLUE + titulo)

#Numeros al Cuadrado
#EACV
def cuadrados(sample):
    lista = []
    for i in sample:
        lista.append(i ** 2)
    return lista

#Mostrar datos
#EACV
print(cuadrados([2, 4, 6, 8, 10]))