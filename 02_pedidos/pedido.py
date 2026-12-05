from producto import Producto

class Pedido:
    def __init__(self, cliente):
        self.cliente = cliente
        self._productos = []

    def agregar_producto(self, producto):
        if not isinstance(producto, Producto):
            raise TypeError('Se espera un Producto')
        self._productos.append(producto)

    def calcular_total(self):
        return sum(producto.obtener_precio() for producto in self._productos)

    def mostrar_resumen(self):
        nombres = ', '.join(p.nombre for p in self._productos) or '(sin productos)'
        return f'Pedido de {self.cliente}: {nombres}. Total: ${self.calcular_total():.2f}'
