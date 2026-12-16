# Clase que representa un producto del restaurante

class Producto:
    def __init__(self, nombre, precio, categoria):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria
        self.disponible = True

    def cambiar_precio(self, nuevo_precio):
        self.precio = nuevo_precio

    def cambiar_disponibilidad(self):
        self.disponible = not self.disponible

    def __str__(self):
        estado = "Disponible" if self.disponible else "No disponible"
        return f"{self.nombre} - ${self.precio:.2f} | {self.categoria} | {estado}"