from producto import Producto
from pedido import Pedido

p1 = Producto('Sensor', 12.5)
p2 = Producto('Cable', 3.25)
pedido = Pedido('Lucía')
pedido.agregar_producto(p1)
pedido.agregar_producto(p2)
print(pedido.mostrar_resumen())
