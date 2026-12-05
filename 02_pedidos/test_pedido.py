import pytest
from producto import Producto
from pedido import Pedido

def test_total():
    p = Pedido('Ana'); p.agregar_producto(Producto('A', 10)); p.agregar_producto(Producto('B', 2.5))
    assert p.calcular_total() == 12.5

def test_pedido_vacio():
    assert Pedido('Ana').calcular_total() == 0

def test_producto_invalido():
    with pytest.raises(ValueError):
        Producto('Fallido', 0)

def test_tipo_incorrecto():
    with pytest.raises(TypeError):
        Pedido('Ana').agregar_producto('Sensor')
