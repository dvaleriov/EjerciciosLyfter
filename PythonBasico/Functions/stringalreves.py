
def reverse_string(my_string):
    reverse = ""
    for index in range(len(my_string)-1, -1, -1):
        reverse = reverse + my_string[index]
    return reverse

def main():
    string = input("Ingrese un texto:")
    print(reverse_string(string))

main()