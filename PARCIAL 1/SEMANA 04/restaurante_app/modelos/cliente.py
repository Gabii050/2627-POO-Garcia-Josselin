# Clase que representa a un cliente del restaurante

class Cliente:
    def __init__(self, nombre, telefono):
        self.nombre = nombre
        self.telefono = telefono
        self.pedidos = []

    def hacer_pedido(self, producto):
        self.pedidos.append(producto)
        return f"{self.nombre} pidió {producto.nombre}"

    def mostrar_pedidos(self):
        if not self.pedidos:
            return f"{self.nombre} no tiene pedidos."
        lista = "\n".join([f"- {p}" for p in self.pedidos])
        return f"Pedidos de {self.nombre}:\n{lista}"

    def __str__(self):
        return f"Cliente: {self.nombre} | Tel: {self.telefono} | Pedidos: {len(self.pedidos)}"