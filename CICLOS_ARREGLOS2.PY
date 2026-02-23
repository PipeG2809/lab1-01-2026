import random

def lanzar_dos_dados():
    return random.randint(1, 6), random.randint(1, 6)

nombre = input("Ingrese su nombre de jugador: ")
numero_lanzamientos = int(input("Ingrese el número de lanzamientos: "))

presadas=0
5_6=0
pate_perro=0

for i in range(numero_lanzamientos):
    dado1, dado2= lanzar_dos_dados()

    if dado1 == dado2:
        presadas+=1

    if (dado1 == 5 and dado2 == 6) or (dado1 == 6 and dado2 == 5 )
        5_6+=1

    if (dado1 == 1 and dado2 == 2) or (dado1 == 2 and dado2 == 1)
        pate_perro+=1

print("")