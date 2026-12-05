class Producto:
    def __init__(self, nombre, precio):
        if precio <= 0:
            raise ValueError('El precio debe ser positivo')
        self.nombre = nombre
        self._precio = precio

    def obtener_precio(self):
        return self._precio

    def mostrar_info(self):
        return f'{self.nombre}: ${self._precio:.2f}'
