lenguajes = ["Python", "Java", "C++", "JavaScript"]

## agregar elementos a la lista
lenguajes.append("Ruby")

## acceder a elementos de la lista
print(lenguajes[0])  # Imprime "Python"

## recorrer la lista con un bucle
for lenguaje in lenguajes:
    print(lenguaje)

### eliminar un elemento de la lista
lenguajes.remove("Java")
print(lenguajes)  # Imprime ['Python', 'C++', 'JavaScript', 'Ruby']

## accedera el ultimo elemento de la lista      
print(lenguajes[-1])  # Imprime "Ruby"