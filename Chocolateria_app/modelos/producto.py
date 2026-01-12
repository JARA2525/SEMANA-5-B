# modelos/producto.py

class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def mostrar(self):
        return f"Producto: {self.nombre} - Precio: ${self.precio}"