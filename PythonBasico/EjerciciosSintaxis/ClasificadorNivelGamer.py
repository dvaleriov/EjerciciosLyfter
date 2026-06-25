print("----- Clasificador de Nivel Gamer -----")

name = input("Ingresa tu nombre de jugador: ")
hours = int(input("Cuantas horas llevas jugando?: "))
is_competitive = input("Juegas competitivo? (si/no): ")

if hours < 10:
    category = "Novato."
    message = "Bienvenido al mundo gamer!"
elif hours < 50:
    category = "Casual"
    message = "Ya le estas agarrando el ritmo."
elif hours < 200:
    category = "Gamer"
    message = "Definitivamente sabes lo que haces."
elif hours >=200 and is_competitive == "si" :
    category = "Pro player"
    message = "Eres una leyenda viviente."
else:
    category = "Gamer"
    message = "Tienes la experiencia, pero aun no entras al competitivo."

print(f"{name}, tu categoria es: {category}")
print(message)