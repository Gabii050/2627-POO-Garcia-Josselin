# Sistema de Gestión de Restaurante
**UNIVERSIDAD ESTATAL AMAZÓNICA**

**Semana 4 - Programación Orientada a Objetos**
**Estudiante:** Josselin Gabriela García Paredes

## Descripción general
Sistema en Python que simula la gestión de un restaurante usando POO y estructura modular. Permite registrar productos, registrar clientes y gestionar sus pedidos.

## ¿Qué hace cada archivo / programa?
- `modelos/producto.py`: Define la clase `Producto`. Guarda nombre, precio, categoría y si está disponible. Tiene métodos para cambiar el precio y cambiar la disponibilidad.
- `modelos/cliente.py`: Define la clase `Cliente`. Guarda nombre, teléfono y su lista de pedidos. Tiene métodos para hacer un pedido y mostrar sus pedidos.
- `servicios/restaurante.py`: Define la clase `Restaurante`. Une todo. Guarda la lista de productos y clientes, y tiene métodos para agregar productos, agregar clientes, mostrar el menú y mostrar los clientes.
- `main.py`: Es el programa principal. Crea los objetos, los relaciona, simula los pedidos y muestra los resultados en pantalla.

## Comparación de enfoques
- **Enfoque tradicional (un solo archivo):** Todo junto, más difícil de encontrar errores y de reutilizar.
- **Enfoque modular (esta semana):** Cada archivo tiene una función, es más ordenado, más fácil de mantener y de ampliar.

## Reflexión
Modularizar permite que el código sea más limpio y reutilizable. Cada módulo se puede probar por separado y el proyecto se entiende más rápido.

## Cómo ejecutar
```bash
cd restaurante_app
python main.py