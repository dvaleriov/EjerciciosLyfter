
my_list = []
highest_number = 0

for i in range(0,10):
    number = int(input(f"Ingrese el {i+1} numero: "))
    my_list.append(number)
    if  number > highest_number:
        highest_number = number
    
print(my_list)
print(f"El numero mas alto ingresado fue: {highest_number}")
