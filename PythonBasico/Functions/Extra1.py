
def character_counter(string, character):
    counter = 0
    for letter in string:
        if character == letter:
            counter += 1
    return counter 


def main():
    string = input("Ingrese un texto: ")
    character = input("Ingrese el caracter que desea buscar: ")
    print(f"Su caracter aparece ",character_counter(string, character)," veces.")


main()