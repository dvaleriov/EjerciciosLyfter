def values_sum(my_list):
    sum = 0
    for element in my_list:
        try:
            num = float(element)
            sum += num
            print(f"{num} sumado correctamente")
        except ValueError:
            print(f"Elemento invalido: {element}")
    print(f"El Total de la suma es: {sum}")


def main():
    try:
        my_list = ['10', 'manzana', '5.5', '3', 'n/a']
        values_sum(my_list)
    except Exception as err:
        exit(f'Error: {err}')


main()