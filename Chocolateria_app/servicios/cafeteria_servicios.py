# servicios/cafeteria_servicios.py

from modelos.producto import Producto
from modelos.pedidos import Pedido

def crear_pedido():
    producto = Producto("Chocolate caliente", 2.50)
    pedido = Pedido(producto, 2)

    print(producto.mostrar())
    print(f"Cantidad: {pedido.cantidad}")
    print(f"Total a pagar: ${pedido.total()}")