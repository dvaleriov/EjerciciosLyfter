
#Este programa intercambia el primer y ultimo elemento de una lista. Debe funcionar con listas de cualquier tamaño.

my_list=[7, 3, 6, 1, 4]
#Guardamos el valor de la primera posicion
number = my_list[0]

#Insertamos el ultimo valor de la lista en la primera posicion y borramos la segunda (Donde se moveria el primero)
my_list.insert(0,my_list[len(my_list)-1])
my_list.pop(1)

#Usamos el valor guardado en la variable number para agregarlo al final, luego borramos el ultimo elemento
my_list.insert(len(my_list)-1,number)
my_list.pop(len(my_list)-1)

print(my_list)

