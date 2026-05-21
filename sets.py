## Set es una coleccion no ordenada, mutable y que no admite elementos 
## duplicados. Es útil para almacenar elementos únicos y realizar operaciones de conjunto como unión, intersección y diferencia.

## Se definen utilizando llaves {} o la función set().

s = {1, 2, 3, 4}
s.add(5)  # Agrega el elemento 5 al conjunto
s.remove(2)  # Elimina el elemento 2 del conjunto
s.discard(3)  # Elimina el elemento 3 del conjunto, no genera error si no existe
s.pop()  # Elimina y devuelve un elemento aleatorio del conjunto
s.clear()  # Elimina todos los elementos del conjunto

## como son un conjunto se puede hacer union, interseccion, diferencia, etc, ejemplo

A = {1, 2, 3}
B = {3, 4, 5}

#Union  
print(A | B)  # Imprime {1, 2, 3, 4, 5}
print(A.union(B))  # Imprime {1, 2, 3, 4, 5}

#Intersección
print(A & B)  # Imprime {3}
print(A.intersection(B))  # Imprime {3}

#Diferencia
print(A - B)  # Imprime {1, 2}
print(A.difference(B))  # Imprime {1, 2}

#Diferencia simétrica (Elementos que están en A o en B pero no en ambos)
print(A ^ B)  # Imprime {1, 2, 4, 5}
print(A.symmetric_difference(B))  # Imprime {1, 2, 4, 5}   