#Titulo
#EACV
from random import sample

import pyfiglet
titulo = pyfiglet.figlet_format("Erick")

#Color
#EACV
from colorama import Fore, Back, Style, init
print(Fore.BLUE + titulo)

#Moda
#EACV
def moda(sample):
    return sum(sample)/len(sample)

#Mostrar datos
#EACV
print(moda([1, 2, 3, 4, 5]))
print(moda([2.3, 5.7, 6.8, 9.7, 12.1, 15.6]))