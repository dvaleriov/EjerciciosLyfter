
my_list= [1, 2, 3, 4, 5, 6, 7, 8, 9]
my_pair_list = []

#Recorre la lista buscando pares, si el valor es par lo añade a una nueva lista
for index in range(0, len(my_list)):
    number = my_list[index]
    if (number % 2) == False:
        my_pair_list.append(number)

#Imprime la nueva lista con los valores pares
print(my_pair_list)