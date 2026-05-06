#Titulo
#EACV
import pyfiglet
titulo = pyfiglet.figlet_format("Erick")

#Color
#EACV
from colorama import Fore, Back, Style, init
print(Fore.BLUE + titulo)

#Area de un Circulo
#EACV
def area_circulo(base, altura):
    return base * altura

#Area de un Cilindro
#EACV
def area_cilindro(radio, altura):
    return 2 * 3.1416 * radio * (radio + altura)

#Mostrar datos
#EACV
print(area_circulo(5, 8))
print(area_cilindro(7, 4))