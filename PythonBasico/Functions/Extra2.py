
def letter_counter(words_list, num):
    words_finded = []
    for word in words_list:
        if len(word) >= num:
            words_finded.append(word)
    return words_finded


def main():
    words=["cielo","sol","maravilloso","día"]
    number = int(input("Ingrese el numero de letras minimas en la palabra: "))
    print(letter_counter(words, number))


main()