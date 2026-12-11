import csv
import os

HEADERS = ["Name", "Section", "Spanish Grade", "English Grade" , "Social Studies Grade", "Science Grade"]

def save_students_info(file_path, students_list):
    with open(file_path, 'w', encoding='utf-8', newline='') as file:

        writer = csv.DictWriter(file, fieldnames=HEADERS)
        writer.writeheader()
        writer.writerows(students_list)
    print("Students were uploaded!! ")

def load_students_info(file_path):
    if not os.path.exists(file_path):
        return None # Asi si el path no esta, avisa
    
    with open(file_path,'r', encoding='utf-8')as file:
        print('The csv file was loaded successfully! ')
        print()
        return list(csv.DictReader(file))
