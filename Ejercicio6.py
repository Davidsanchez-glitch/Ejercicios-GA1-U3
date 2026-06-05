# JDSO
import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("DAVID SANCHEZ")
print(titulo)

# Ejercicios de Listas

dias = [31,28,31,30,31,30,31,31,30,31,30,31]
nombre_mes = ["Enero","Febrero","Marzo","Abril","Mayo","Junio",
              "Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"]
while True:
    mes = int(input("Introduce un mes (1-12):"))
    if mes < 1 or mes > 12:
        print("Error: mes incorrecto.")
    if mes>=1 and mes<=12: break
print("El mes de",nombre_mes[mes-1],"tiene",dias[mes-1],"días.")