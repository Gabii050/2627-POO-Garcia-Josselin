# Archivo principal: crea los objetos y ejecuta el sistema
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def main():
    mi_restaurante = Restaurante("El Buen Sabor")

    plato1 = Producto("Encebollado", 3.50, "Plato principal")
    plato2 = Producto("Seco de pollo", 4.00, "Plato principal")
    bebida1 = Producto("Jugo de naranja", 1.50, "Bebida")

    cliente1 = Cliente("Jostyn Jiménez", "0959800668")
    cliente2 = Cliente("Mayra Gonzáles", "0979998698")

    mi_restaurante.agregar_producto(plato1)
    mi_restaurante.agregar_producto(plato2)
    mi_restaurante.agregar_producto(bebida1)
    mi_restaurante.agregar_cliente(cliente1)
    mi_restaurante.agregar_cliente(cliente2)

    print(cliente1.hacer_pedido(plato1))
    print(cliente1.hacer_pedido(bebida1))
    print(cliente2.hacer_pedido(plato2))

    mi_restaurante.mostrar_menu()
    mi_restaurante.mostrar_clientes()

if __name__ == "__main__":
    main()