
class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad


    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre} | Especie: {self.especie} | Edad: {self.edad} años")


    def hacer_sonido(self):
        especie_limpia = self.especie.strip().lower()
        if especie_limpia == "perro":
            print(f"{self.nombre}: Guau, guau!")
        elif especie_limpia == "gato":
            print(f"{self.nombre}: Miau!")
        elif especie_limpia in ("ave", "pajaro"):
            print(f"{self.nombre}: Pio, pio!")
        else:
            print(f"{self.nombre} ({self.especie}) hace un sonido.")