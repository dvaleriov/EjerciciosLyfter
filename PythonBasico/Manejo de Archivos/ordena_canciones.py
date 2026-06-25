def songs_sorter(path, path2):
    with open(path, 'r', encoding='utf-8') as file:
        lines = file.readlines()

        order_list= sorted(lines)
        newstring = "".join(order_list)
    
    with open(path2, 'w', encoding='utf-8') as file:
        file.write(newstring)


def main():
    try:
        songs_sorter('songs.txt','order_songs.txt')
    except Exception:
        print("Algo salio mal")


main()