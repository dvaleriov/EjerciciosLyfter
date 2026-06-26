import csv

def videogames_request(num):
    headers = ["Name","Genre","Developer","Classification"]
    videogames_list = []

    for vg in range(num):
        name = input("Ingrese el nombre: ")
        genre = input("Ingrese el genero: ")
        developer = input("Ingrese el desarrollador: ")
        classification = input("Ingrese la calificacion: ")

        videogame = [name,genre,developer,classification]
        videogames_dict ={}
        
        for i in range(0,len(headers)):
            videogames_dict[headers[i]] = videogame[i]

        videogames_list.append(videogames_dict)
        print("Video juego guardado exitosamente!")
        print()

    return videogames_list


def save_videogames_info( file_path,data):
    with open(file_path, 'w', encoding='utf-8',newline='') as file:
        #Generamos las columnas con los keys
        headers = data[0].keys()

        #Iniciamos el escritor con el archivo y los encabezados
        writer = csv.DictWriter(file, fieldnames=headers, dialect='excel-tab')

        #Escribimos la primera linea y las listas de todos los videojuegos
        writer.writeheader()
        writer.writerows(data)


def main():
    try:
        try:
            number = int(input("Ingrese cuantos juegos desea agregar: "))
        except ValueError as err:
            print(f"Debe ingresar un caracter numerico. Error {err}")
        save_videogames_info('videogames_info_tab.csv',videogames_request(number))
    except Exception as err:
        print(f"Error: {err}")

main()