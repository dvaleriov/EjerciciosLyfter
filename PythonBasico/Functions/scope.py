element = 40

def new_variable():
    variable = "Variable local",
    global element
    element = 20


variable = variable + 4 
# Al intentar acceder a una variable declarada dentro de
# una funcion el programa no la reconoce como una variable definida


new_variable()
print(element)