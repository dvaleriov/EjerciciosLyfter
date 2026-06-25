print("------ El numero mayor ------")
print()

largest_number = 0

for i in range(3):
    number = int(input("Ingrese un numero: "))
    if number > largest_number:
        largest_number = number

print()
print(f"El numero mayor ingresado fue: {largest_number}")