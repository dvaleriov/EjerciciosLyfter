def request_name():
    try:
        name = input("Ingrese su nombre: ")
        if name.isdigit():
            raise ValueError("El nombre no puede ser un numero")
        return name
    except ValueError as err:
        exit(err)


def request_age():
    try:
        age = int(input("Ingrese su edad: "))
        return age
    except ValueError:
        exit("Numero no valido")


def main():
    try:
        name = request_name()
        age = request_age()
        print(f"Hola {name}, su edad es {age}.")
    except Exception as ex:
        exit(f"Algo salio mal. Error {ex}")


main()
