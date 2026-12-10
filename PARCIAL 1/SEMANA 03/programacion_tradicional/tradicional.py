
def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota: ").strip()

    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota: "))
            if edad >= 0:
                break
            print("La edad no puede ser negativa.")
        except ValueError:
            print("Ingrese un numero entero valido.")

    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    print("\n--- Informacion de la Mascota (Programacion Tradicional) ---")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} años")



def main():
    nombre, especie, edad = registrar_mascota()
    mostrar_mascota(nombre, especie, edad)


if __name__ == "__main__":
    main()