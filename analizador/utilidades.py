def contar_palabras(texto):
    return len(texto.split()) ## como length no funciona con strings, se puede usar split para dividir el texto en palabras y luego contar cuantas palabras hay con len

def a_mayusculas(texto):
    return texto.upper()