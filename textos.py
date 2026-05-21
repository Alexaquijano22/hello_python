# Esta bien usarla pero cada que se quiera usar una funcion del modulo utilidades, se tendria que escribir utilidades.contar_palabras() o utilidades.a_mayusculas(), lo cual puede ser un poco tedioso si se van a usar muchas funciones del modulo utilidades, por eso es mejor usar from analizador import utilidades, asi se pueden usar las funciones directamente sin tener que escribir el nombre del modulo cada vez.
import analizador.utilidades as utilidades
## Utilizando from es mas facil la importacion futura de muchos modulos 
from analizador import utilidades

mi_frase = "La modularidad es la clave del software profesional."

print(utilidades.contar_palabras(mi_frase))  ## Devuelve el numero de palabras en la frase
print(utilidades.a_mayusculas(mi_frase))  ## Devuelve el texto en mayúsculas