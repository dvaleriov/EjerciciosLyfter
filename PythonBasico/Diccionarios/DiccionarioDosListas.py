
list_a = ["first_name" , "last_name" , "role"]
list_b = ["Daniel", "Valerio", "Software Developer"]

dictionary_of_lists = {
}

for i in range (0,len(list_a)):
    dictionary_of_lists[list_a[i]] = list_b[i]

print(dictionary_of_lists)

