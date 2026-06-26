numbers_list = [1, 4, 6, 7, 13, 9, 67]

def prime_list(list):
    new_list = []

    for number in list:
        if number % 2 ==0:
            new_list.append(number)
            
    return new_list

print(prime_list(numbers_list))