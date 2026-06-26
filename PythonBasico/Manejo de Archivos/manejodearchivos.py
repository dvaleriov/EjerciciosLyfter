
#lectura de archivo
def read_complete_file(path):
    # Usamos 'with' para un manejo seguro del archivo
    with open(path, 'r', encoding='utf-8') as file:
        content = file.read()
        print(content)


#Lectura por lineas
def read_file_by_lines(path):
    with open(path, 'r', encoding='utf-8') as file:
        lines = file.readlines()

        # Iteramos sobre la lista de líneas obtenida
        for number, line in enumerate(lines, start=1):
            # Usamos strip() para remover los saltos de línea y limpiar espacios
            print(f"Line {number}: {line.strip()}")


#Escritura con w, si el archivo no existe, lo crea
def write_new_file(path, text):
    with open(path, 'w', encoding='utf-8') as file:
        file.write(text)


#Escritura con a, si el archivo no existe da error
def append_to_file(path, extra_text):
    with open(path, 'a', encoding='utf-8') as file:
        # Añadimos un salto de línea antes del nuevo texto para no pegarlo al anterior
        file.write("\n" + extra_text)



def main():
    #Lectura archivo
    read_complete_file('quijote.txt')
    #Lectura por lineas
    read_file_by_lines('quijote.txt')
    #Escritura
    new_text = "Capítulo II. Que trata de la primera salida que de su tierra hizo el ingenioso Don Quijote."
    write_new_file('quijote_capitulo2.txt', new_text)
    #Agrega contenido
    additional_text = "Hechas, pues, estas prevenciones, no quiso aguardar más tiempo a poner en efeto su pensamiento..."
    append_to_file('quijote_capitulo2.txt', additional_text)


