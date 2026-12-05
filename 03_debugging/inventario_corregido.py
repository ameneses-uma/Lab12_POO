class Articulo:
    def __init__(self, nombre, stock):
        if stock < 0:
            raise ValueError('Stock inicial inválido')
        self.nombre, self._stock = nombre, stock

    def vender(self, cantidad):
        if 0 < cantidad <= self._stock:
            self._stock -= cantidad
            return True
        return False

    def consultar_stock(self):
        return self._stock

if __name__ == '__main__':
    a = Articulo('Sensor', 3)
    assert a.vender(5) is False
    assert a.consultar_stock() == 3
    assert a.vender(3) is True
    assert a.consultar_stock() == 0
    print('Pruebas manuales correctas')
