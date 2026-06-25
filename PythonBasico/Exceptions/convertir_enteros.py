def integer_converter(my_list):
        new_list = []
        for element in my_list:
            try:
                num = int(element)
                print(f"'{element}' convertido a : {num}")
            except ValueError:
                print(f"No se pudo convertir el elemento: {element}")
                num = element
            new_list.append(num)
        return new_list


def main():
    try:
        list = ["4", "hola", "10", "5.2"]
        print("Resultado:")
        integer_converter(list)
    except Exception:
        exit("Algo salio mal")


main()