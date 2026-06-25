print("----- Simulador de Ahorro -----")

name = input("Ingresa tu nombre: ")
monthly_savings = float(input("Cuantos dolares ahorras por mes?: "))
months = int(input("Cuantos mese deseas simular?: "))
total_savings = 0

for month in range(1, months +1):
    total_savings = total_savings + monthly_savings
    print(f"Mes {month}: total acumulado = {total_savings}")

print()
print(f"{name}, en {months} meses habras ahorrado: {total_savings} dolares.")
