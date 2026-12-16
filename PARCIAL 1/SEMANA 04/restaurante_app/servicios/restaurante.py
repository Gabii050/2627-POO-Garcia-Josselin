# Clase que gestiona las operaciones principales del sistema
from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    def mostrar_menu(self):
        print(f"\n--- MENÚ DE {self.nombre.upper()} ---")
        for p in self.productos:
            print(p)

    def mostrar_clientes(self):
        print(f"\n--- CLIENTES DE {self.nombre.upper()} ---")
        for c in self.clientes:
            print(c)
            print(c.mostrar_pedidos())