
def discounts_excercise():
    print("---- Ejercicio Descuentos ----")
    #Variables ejercicio 
    product_price = int(input("Ingrese el precio del producto: "))
    discount = 0
    final_price = 0

    if product_price < 100:
        discount = product_price * 0.02
    else:
        discount = product_price * 0.10

    final_price = product_price - discount
    print(f"El precio final del producto es de: {final_price}")

def ten_minutes_seconds():
    print("---- Ejercicio tiempo en segundos ----")

    seconds_left = 0
    seconds = int(input("Ingrese el tiempo en segundos: "))

    if seconds < 600:
        seconds_left = 600 - seconds
        print(f"Los segundos faltantes para los 10 minutos son: {seconds_left}")
    elif seconds == 600:
        print("Los segundos equivalen a 10 minutos")
    else:
        print("Los segundos ingresados son mayor a los 10 minutos")

def sum_to_n():
    print("---- Ejercicio de suma hasta n ----")

    number = int(input("Ingrese un numero: "))
    counter = 1
    sum = 0

    while (counter <= number):
        sum = sum + counter
        counter = counter + 1

    print(f"El resultado de la suma de 1 hasta {number} es de: {sum}")

def print_excercises():
    print("---- Bienvenido a los ejercicios extra de sintaxis 1 ----")
    print()

    print("Ejericio 1: Descuentos ")
    print("Ejericio 2: Tiempo en segundos ")
    print("Ejericio 3: Sumatoria ")
    print()
    option = int(input("Ingrese la opcion que desea visualizar: "))

    while option != 4:

        if option == 1:
            print()
            discounts_excercise()
        elif option ==2:
            print()
            ten_minutes_seconds()
        else:
            print()
            sum_to_n()

        print()
        option = int(input("Si desea ver otro ejercicio indique su numero o (4) para salir: "))

print_excercises()