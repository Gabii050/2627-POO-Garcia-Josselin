from mascota import Mascota


def main():
    mascota1 = Mascota("Max", "Perro", 4)
    mascota2 = Mascota("Mihi", "Gato", 1)

    print("--- Registro de Mascotas (Programacion Orientada a Objetos) ---")
    for mascota in (mascota1, mascota2):
        mascota.mostrar_informacion()
        mascota.hacer_sonido()


if __name__ == "__main__":
    main()