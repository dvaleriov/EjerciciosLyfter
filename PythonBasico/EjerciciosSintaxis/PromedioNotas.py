print("---- Calculo de Notas ----")
print()

total_grades = int(input("Ingrese la cantidad de notas: "))
approved_grades = 0
failing_grades = 0
sum_approved_grades = 0
sum_failing_grades = 0
sum_total_grades = 0

for grade_counter in range(total_grades):
    grade = int(input(f"Digite la nota numero {grade_counter+1}: "))
    if grade >= 70:
        approved_grades = approved_grades + 1
        sum_approved_grades = sum_approved_grades + grade
    else:
        failing_grades = failing_grades + 1
        sum_failing_grades = sum_failing_grades + grade
    sum_total_grades = sum_total_grades + grade

print()    
print("--- Resumen de Calificaciones ---")
print(f"El total de notas aprobadas es: {approved_grades}")
print(f"El total de notas desaprobadas es: {failing_grades}")
if approved_grades > 0:
    print(f"El promedio de las notas aprobadas es: {sum_approved_grades/approved_grades}")
else:
    print("No hay notas aprobadas")
if failing_grades > 0:
    print(f"El promedio de las notas desaprobadas es: {sum_failing_grades/failing_grades}")
else:
    print("No hay notas desaprobadas")
print(f"El promedio de todas las notas es: {sum_total_grades/total_grades}")
print("Fin del programa!.")

