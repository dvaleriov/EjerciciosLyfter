import random

def guess_secret_number():
    print("---- Adivina el numero secreto del 1 al 10 ----")

    secret_number = random.randint(1,10)
    number = int(input("Ingrese un numero: "))

    while number != secret_number:
        number = int(input("Numero incorrecto, intente nuevamente: "))

    print("Haz adivinado el numero secreto.")

def magic_tirthy():
    print("---- El 30 ----")
    sum = 0
    counter = 1
    result = False

    while counter <=3:
        number = int(input("Ingrese un numero: "))
        if number == 30:
            result = True
        sum = sum + number
        counter = counter + 1
    
    if result:
        print("Correcto")
    elif sum ==30:
        print("Correcto")
    else:
        print("Incorrecto")


def print_excercises():
    print("---- Bienvenido a los ejercicios extra de sintaxis 2 ----")
    print()

    print("Ejericio 1: Numero Secreto ")
    print("Ejericio 2: El 30 magico ")
    print()
    option = int(input("Ingrese la opcion que desea visualizar: "))

    while option != 3:

        if option == 1:
            print()
            guess_secret_number()
        elif option ==2:
            print()
            magic_tirthy()

        print()
        option = int(input("Si desea ver otro ejercicio indique su numero o (3) para salir: "))

print_excercises()
