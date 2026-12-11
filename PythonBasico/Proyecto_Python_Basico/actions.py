import csv
import data

SUBJECTS = ["Spanish Grade", "English Grade", "Social Studies Grade", "Science Grade"]

def add_students(students_list,num):
    for s in range(num):
        name = input("Name: ")
        section = input("Section: ")
        students_list.append(
            {
                "Name":name,
                "Section":section,
                "Spanish Grade": get_valid_grade("Spanish"),
                "English Grade": get_valid_grade("English"),
                "Social Studies Grade": get_valid_grade("Social Studies"),
                "Science Grade": get_valid_grade("Science")
            })


def view_students_info(students_list):
    for student in students_list:
        print(student)


def delete_student(student_list):
    name = input("Name of the student to delete: ").strip()
    section = input("Section: ").strip()

    found_index = -1
    for i in range(len(student_list)):
        student = student_list[i]

        if student["Name"].lower() == name.lower() and student["Section"] == section:
            found_index = i
            break

    if found_index == -1:
        print("Student not found! :( ")
        return
        
    confirmation = input(f"Delete the student: {name} from section: {section}? (y/n): ").strip().lower()
    if confirmation == "y":
        student_list.pop(found_index)
        print("The student was deleted! ")
    else:
        print("Deletion was cancelled. ")


def get_valid_grade(subj):
    while True:
        try:
            grade = float(input(f'{subj} grade: '))
            if 0 <= grade <= 100:
                return grade
            
            print("Grade must be between 0 and 100.")
        except ValueError:
            print("Please enter a number.")


def average_grades(student):
    average = 0
    grades = [
        float(student["Spanish Grade"]),
        float(student["English Grade"]),
        float(student["Social Studies Grade"]),
        float(student["Science Grade"]),
    ]
    average = sum(grades) / len (grades)

    return average


def top_three(students_list):
    top_three = sorted(students_list, key=average_grades, reverse=True)[:3]

    for position, student in enumerate(top_three, start=1):
        average = average_grades(student)
        print(f"{position}. {student['Name']} - {student['Section']} | Average: {average:.2f}")


def view_failed_students(students_list):
    found_any = False

    for student in students_list:
        failed_subjects = []
        for subject in SUBJECTS:
            if float(student[subject]) < 60:
                failed_subjects.append(subject)

        if len(failed_subjects) > 0:
            found_any = True
            print(f"{student['Name']} from section: {student['Section']}")
            for subject in failed_subjects:
                print(f"{subject}: {student[subject]}.")

    if not found_any:
        print("No students failed any subject! ")

def general_average(students_list):
    if not students_list:
        print("No students to show")
        return

    total = 0
    for student in students_list:
        total += average_grades(student)

    general = total / len(students_list)
    print(f"General average of all students: {general:.2f}")



