
employees = [
    {"name": "Carlos", "email": "carlos@empresa.com", "department": "Ventas"},
    {"name": "Ana", "email": "ana@empresa.com", "department": "TI"},
    {"name": "Luis", "email": "luis@empresa.com", "department": "Ventas"},
    {"name": "Sofía", "email": "sofia@empresa.com", "department": "RRHH"},
]

dictionary_of_departments = {}

for employee in employees:
    department = employee["department"]

    #Crea una lista con el nombre del departamento si el departamento no existe en el diccionario
    if department not in dictionary_of_departments:
        dictionary_of_departments[department] = []
    
    #Agrega los nombres y correos a la lista con el nombre del departamento
    dictionary_of_departments[department].append(
        {
            "name": employee["name"],
            "email": employee["email"]
        }
    )

print(dictionary_of_departments)