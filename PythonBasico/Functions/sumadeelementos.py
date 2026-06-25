def sum_of_numbers(numbers_list):
    total = 0
    for number in numbers_list:
        total += number
    return total


def main():
    numbers_list = [4, 6, 2, 29]
    print(sum_of_numbers(numbers_list))


main()
