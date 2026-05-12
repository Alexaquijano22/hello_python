edad_str = input("Ingrese su edad: ")

try:
    edad_int = int(edad_str)
    print(f"Su edad es: {edad_int}")
except ValueError:
    print("Error: Debe ingresar un número válido para la edad.")

print("Programa continua ejecutandose.")