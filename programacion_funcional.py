def saludar(nombre):
 return f"Hola, {nombre}"
 
# Asignamos la función (sin llamarla) a una variable
mi_funcion_saludo = saludar

# Ahora la variable se puede usar como la función original
print(mi_funcion_saludo("Ana")) # Salida: Hola, Ana
def responder(funcion_saludo, nombre):
 print("Recibiendo saludo...")
 print(funcion_saludo(nombre))
responder(saludar, "Carlos") # Pasamos la función 'saludar' como un argumento