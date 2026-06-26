#Vamos a separar las funciones para que una cuente la cantidad de mayusculas y
#  otra la cantidad de minusculas, segun lo visto en los videos
def upper_cases_counter(my_string):
    uppers = 0
    for character in my_string:
        if character.isupper():
            uppers += 1
    return uppers


def lower_cases_counter(my_string):
    lowers = 0
    for character in my_string:
        if character.islower():
            lowers += 1
    return lowers

def main():
    string = "I love Nacion Sushi"
    print(string)
    print(f"There's {upper_cases_counter(string)} upper cases and {lower_cases_counter(string)} lower cases.")

main()