# JDSO
import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("DAVID SANCHEZ")
print(titulo)

# Ejercicios de Listas

lista = []
numero = int(input("Introduce un número en la lista:"))
while numero>=0:
    lista.append(numero)
    numero = int(input("Introduce un número en la lista:"))

for numero in lista:
    print(numero," ",end="")