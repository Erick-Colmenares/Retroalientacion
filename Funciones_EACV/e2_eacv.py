#Titulo
#EACV
import pyfiglet
titulo = pyfiglet.figlet_format("Erick")

#Color
#EACV
from colorama import Fore, Back, Style, init
print(Fore.BLUE + titulo)

#Saludo Personalizado
#EACV
def saludo(nombre):
    print("Hola ", nombre)
saludo("Erick")