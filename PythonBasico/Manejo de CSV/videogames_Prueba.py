def videogames_request(num):
    videogames_list=[]

    for vg in range (num):
        videogame = {
            "Name":input("Ingrese el nombre: "),
            "Genre": input("Ingrese el genero: "),
            "Developer": input("Ingrese el desarrollador: "),
            "classification": input("Ingrese la calificacion: ")
        }
        videogames_list.append(videogame)    

    print(videogames_list)

videogames_request(2)

