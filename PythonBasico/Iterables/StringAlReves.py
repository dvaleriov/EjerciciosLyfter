
#Para este ejercicio tuve que investigar sobre el error string index out of range
#Y probar imprimiendo los index en cada iteracion para ver donde estaba el problema

my_string = "Pizza con piña"

for index in range(len(my_string)-1,-1,-1):
    letter = my_string[index]
    print(letter)
    