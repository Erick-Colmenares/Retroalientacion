#Titulo
#EACV
import pyfiglet
titulo = pyfiglet.figlet_format("Erick")

#Color
#EACV
from colorama import Fore, Back, Style, init
print(Fore.BLUE + titulo)

#Factorial
#EACV
n = int(input("Ingrese un numero: "))
def numero(numero):
    tmp = 1
    for i in range(numero):
        tmp *= i + 1
    return tmp
print(numero(n))