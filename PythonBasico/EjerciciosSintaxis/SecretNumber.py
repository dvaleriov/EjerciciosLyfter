import random

print("----- Adivina el numero secreto ----")
print()

secret_number = random.randint(1,10)
number = int(input("Ingrese un numero entre 1 y 10: "))

while number != secret_number:
    print("Buen intento, pero no es el correcto ")
    number = int(input("Ingresa un nuevo numero: "))

print()
print("Felicidades, haz adivinado el numero secreto!")