#Value Error

try:
    int("abc")
except ValueError as e:
    print(f"Error [ValueError]: No se pudo convertir el valor 'abc' a un entero. Detalles: {e}")


# TypeErrortry:
try:
    "2" + 2
except TypeError as e:
    print(f"Error [TypeError]: Intentaste combinar un string con un número. Detalles: {e}")


#Key Error
try:
    my_dict = {"a": 1}
    value = my_dict["b"]
except KeyError as e:
    print(f"Error [KeyError]: La clave 'b' no existe en el diccionario. Detalles: {e}")


#IndexError
try:
    my_list = [1, 2, 3]
    value = my_list[10]
except IndexError as e:
    print(f"Error [IndexError]: El índice 10 está fuera del rango de la lista. Detalles: {e}")

#AttributeError
try:
    obj = 10
    obj.some_method()
except AttributeError as e:
    print(f"Error [AttributeError]: El objeto de tipo 'int' no tiene el atributo 'some_method'. Detalles: {e}")


#ZeroDivisionError 
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"Error [ZeroDivisionError]: Intentaste dividir 10 entre 0. Detalles: {e}")



#Buenos Patrones
#Captura solo las expeptionsesperadas
divisor = 0
try:
    resultado = 10 / divisor
    print (resultado)
except ZeroDivisionError:
    print("El divisor no puede ser cero.")

#Antipatron
#Capturar todo en un solo Expection
try:
    resultado = 10 / divisor
except Exception:
    print("Algo salió mal.")  # Difícil de depurar y entender.