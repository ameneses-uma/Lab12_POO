class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo 
        self.autor = autor
        self.anio = anio
        self._disponible = True

    def prestar(self):
        if not self._disponible:
            return False
        self._disponible = False
        return True

    def devolver(self):
        self._disponible = True
        return True

    def mostrar_info(self):
        estado = 'Disponible' if self._disponible else 'Prestado'
        return f'{self.titulo} - {self.autor} ({self.anio}): {estado}'

class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro):
        if not isinstance(libro, Libro):
            raise TypeError('Se espera un Libro')
        self.libros.append(libro)

    def buscar_por_titulo(self, titulo):
        for libro in self.libros:
            if libro.titulo == titulo:
                return libro
        return None

    def listar_disponibles(self):
        return [libro for libro in self.libros if libro._disponible]

    def prestar_por_titulo(self, titulo):
        libro = self.buscar_por_titulo(titulo)
        return libro.prestar() if libro is not None else False