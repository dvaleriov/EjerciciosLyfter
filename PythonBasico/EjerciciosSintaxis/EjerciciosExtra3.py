def unit_converter():
    print("---- Convertidor de Unidades ----")
    print()

    Celcius = int(input("Ingrese temperatura en Celsius: "))

    fahrenheit = (Celcius * 1.8)+32
    kelvin = Celcius + 273.15

    print(f"Fahrenheit: {fahrenheit}")
    print((f"Kelvin: {kelvin}"))
    print()

def multiplier():
    print("---- Tabla de multiplicar ----")
    print()

    number = int(input("Ingrese un numero del 1 al 10: "))

    print()
    print(f"La tabla del {number} es: ")
    for num in range(1, 13):
        print(f"{number} x {num} = {number * num}")

def print_excercises():
    print("---- Bienvenido a los ejercicios extra de sintaxis 3 ----")
    print()

    print("Ejericio 1: Convertidor de Unidades ")
    print("Ejericio 2: Tabla de Multiplicar ")
    print()
    option = int(input("Ingrese la opcion que desea visualizar: "))

    while option != 3:

        if option == 1:
            print()
            unit_converter()
        elif option ==2:
            print()
            multiplier()

        print()
        option = int(input("Si desea ver otro ejercicio indique su numero o (3) para salir: "))

print_excercises()