import actions
import data
import csv
import os

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def pause():
    input("\nPress Enter to continue...")


def menu():
    students_list = []
    while True:
        clear_screen()
        print("--- Welcome to Lyfter Institude of General Studies System ---")
        print()
        print("1. Add students information")
        print()
        print("2. View students information")
        print()
        print("3. Delete student information")
        print()
        print("4. Hall of fame (Top 3 students)")
        print()
        print("5. Students who failed")
        print()
        print("6. Grades average ")
        print()
        print("7. Export students data")
        print()
        print("8. Import students data")
        print()
        print("9. Exit")
        print()

        try:
            option = int(input("Please, select a following valid option: "))
        except ValueError:
            print("You have to select a valid option")
            continue

        if option < 1 or option > 9:
            print("You have to select a valid option")
            continue

        if option ==1: #1. Add students information
            print("\n")
            num = int(input("How many students would you like to add: "))
            actions.add_students(students_list,num)

        elif option == 2: #2. View students 
            print("\n")
            actions.view_students_info(students_list)

        elif option == 3: #3. Delete student information
            print("\n")
            actions.delete_student(students_list)

        elif option == 4: #4. Hall of fame (Top 3 students)
            print("\n")
            actions.top_three(students_list)

        elif option == 5: #5. Students who failed
            print("\n")
            actions.view_failed_students(students_list)

        elif option == 6: #6. Grades average
            print("\n")
            actions.general_average(students_list)

        elif option == 7: #7. Export students data
            print("\n")
            data.save_students_info('students_info.csv',students_list)

        elif option == 8: #8. Import students data
            print("\n")
            info = data.load_students_info('students_info.csv')
            if info is None:
                print("No exported file was found")
            else:
                students_list = info
                print("Data imported")

        elif option == 9: #9. Exit
            print("Program finished")
            break

        pause()
