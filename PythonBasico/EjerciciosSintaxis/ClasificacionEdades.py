print("----- Clasificación según su edad -----")
print()

name = input("Ingrese su nombre: ")
last_name = input("Ingrese su apellido: ")
age = int(input("Cuantos años tienes?: "))
print()

if age < 2:
    message = "eres un Bebé."
elif age < 11:
    message = "eres un Niño."
elif age < 13:
    message = "eres un Preadolescente."
elif age < 18:
    message = "eres un Adolescente"
elif age < 30:
    message = "eres un Adulto Joven."
elif age < 60:
    message = "eres un Adulto."
else:
    message = "ya eres un adulto Mayor."

print(f"{name} {last_name}, {message}")