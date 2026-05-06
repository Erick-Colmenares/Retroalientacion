#Titulo
#EACV
import pyfiglet
titulo = pyfiglet.figlet_format("Erick")

#Color
#EACV
from colorama import Fore, Back, Style, init
print(Fore.BLUE + titulo)

#IVA
#EACV
def factura(cuenta, impuesto = 21):
    return cuenta + cuenta * impuesto/100

#Mostrar datos
#EACV
print(factura(1500, 15))
print(factura(1500))