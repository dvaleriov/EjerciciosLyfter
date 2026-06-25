
def order_string(my_string):

    strings_list = []
    word = ""
    #Recorremos la lista y creamos las palabras hasta que haya un "-", luego las agregamos a la nueva lista
    for index in range(len(my_string)):
        character = my_string[index]

        if character != "-":
            word += character

        if character == "-":
            strings_list.append(word)
            word = ""
            
        elif index == len(my_string)-1:
            strings_list.append(word)

    #Con la lista creada, la ordenamos usando el sorted y luego la convertimos en string con el join
    order_list = sorted(strings_list)
    newstring = "-".join(order_list)
    
    return newstring

print(order_string("python-variable-funcion-computadora-monitor"))



