import os


def addition(num1,num2):
    try:
        add_result= num1 + num2
        return add_result
    except ValueError as err:
        print(f"El caracter ingresado debe ser numeral. Error: {err}")


def subtraction(num1,num2):
    try:
        sub_result= num1 - num2
        return sub_result
    except ValueError as err:
        print(f"El caracter ingresado debe ser numeral. Error: {err}")


def multiplication(num1, num2):
    try:
        mult_result = num1 * num2
        return mult_result
    except ValueError as err:
        print(f"El caracter ingresado debe ser numeral. Error: {err}")


def division(num1, num2):
    try:
        div_result = num1 / num2
        return div_result
    except ZeroDivisionError as err:
        print(f"El numero divisor debe ser mayor a cero. Error: {err}")
        print("La division no fue realizada")
    except ValueError as err:
        print(f"El caracter ingresado debe ser numeral. Error: {err}")
    return num1


def delete_result(result):
    result = 0
    return result


def print_menu():
    print()
    print("----- Calculadora por linea de comando -----")
    print()
    print("1. Suma ")
    print("2. Resta")
    print("3. Multiplicacion")
    print("4. Division")
    print("5. Borrar resultado")
    print("6.Salir")
    print()


def limpiar():
    input("Presione una tecla para continuar...")
    os.system('cls')


def menu():
    value = 1
    while True:
        print(f"El valor actual es: {value}")
        
        try:
            selection = int(input("Digite el numero de la operacion que desea realizar: "))
            if selection ==1 :
                value2 = int(input("Digite el numero que desea sumar: "))
                value = addition(value, value2)
                print(f"El resultado de la suma fue: {value}")

            if selection ==2 :
                value2 = int(input("Digite el numero que desea restar: "))
                subtraction(value, value2)
                value = subtraction(value, value2)
                print(f"El resultado de la resta fue: {value}")

            if selection ==3 :
                value2 = int(input("Digite el numero que desea multiplicar: "))
                value = multiplication(value, value2)
                print(f"El resultado de la multiplicacion fue: {value}")

            if selection ==4 :
                value2 = int(input("Digite el numero que desea dividir: "))
                value = division(value, value2)
                print(f"El resultado de la division fue: {value}")

            if selection ==5 :
                value = delete_result(value)
                print(f"Se ha borrado el resultado")

            if selection ==6 :
                print("Saliendo....")
                exit()

            if selection >6 or selection < 0 :
                raise ValueError("El numero debe estar dentro del rango de opciones")
            
            limpiar()
            print_menu()

        except ValueError as ex:
            print (f"El caracter ingresado debe ser numeral. Error: {ex}")


def main():
    try:
        print_menu()
        menu()
    except Exception as ex:
        exit()


main()


