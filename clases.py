## Clases en Python:
## 
class Libro:
    ## Metodo constructor de la clase libro, se ejecuta cada vez que se crea un objeto de la clase libro
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        ## Atributo prestado, por defecto es False, indica si el libro esta prestado o no
        self.prestado = False 

    ## Metodo prestar, cambia el estado del libro a prestado, si el libro no esta prestado, si ya esta prestado, muestra un mensaje indicando que el libro ya esta prestado
    def prestar(self):
        if not self.prestado:
            self.prestado = True
            print(f"El libro '{self.titulo}' ha sido prestado.")
        else:
            print(f"El libro '{self.titulo}' ya está prestado.")

    ## Metodo devolver, cambia el estado del libro a no prestado, si el libro esta prestado, si el libro no esta prestado, muestra un mensaje indicando que el libro no estaba prestado
    def devolver(self):
        if self.prestado:
            self.prestado = False
            print(f"El libro '{self.titulo}' ha sido devuelto.")
        else:
            print(f"El libro '{self.titulo}' no estaba prestado.")

## Instancia de la clase libro, se crea un objeto de la clase libro
libro1 = Libro("El Quijote", "Miguel de Cervantes") 
libro2 = Libro("Ama y no sufras", "Walter Riso")

print(libro1.titulo) 
print(libro2.titulo) 