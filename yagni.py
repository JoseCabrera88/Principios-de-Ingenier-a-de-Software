class Libro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor

    def mostrar_info(self):
        return f"Título: {self.titulo}, Autor: {self.autor}"

libro = Libro("1984", "George Orwell")
print(libro.mostrar_info())  