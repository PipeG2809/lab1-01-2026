import random

def lanzar_dos_dados():
    dado1 = random.randint(1, 6)
    dado2 = random.randint(1, 6)
    return dado1, dado2

print("=== LANZAMIENTO DE DADOS ===")

nombre = input("Ingrese su nombre por favor: ")

dado1, dado2 = lanzar_dos_dados()

print("Resultado del lanzamiento:")
print("Dado 1:", dado1)
print("Dado 2:", dado2)

if dado1 == dado2:
    print(f"Felicitaciones {nombre} Puedes sacar una ficha")
else:
    print("Turno del siguiente jugador")
