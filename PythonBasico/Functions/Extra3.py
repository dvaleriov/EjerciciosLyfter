def vowel_couter(string):
    counter = 0
    for letter in string:
        if letter.lower() in "aeiou":
            counter += 1
    return counter


def main():
    string = input("Digite un texto: ")
    print(f"Se encontraron ",vowel_couter(string) ," vocales")


main()