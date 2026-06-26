import math


def is_prime(number):
    if number <= 1:
        return False
    
    square = math.sqrt(number)

    for  i in range (2,int(square)+1):
        if number % i == 0:
            return False 
        
    return True


def prime_numbers_list(list):
    new_list = []

    for number in list:
        if is_prime(number):
            new_list.append(number)

    return new_list


def main():
    numbers_list = [1, 4, 6, 7, 13, 9, 67]
    print(prime_numbers_list(numbers_list))

main()