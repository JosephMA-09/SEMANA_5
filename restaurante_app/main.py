from servicios.restaurante import Restaurante
from modelos.producto import Producto
from modelos.cliente import Cliente

def main():
    # Crear restaurante
    restaurante = Restaurante("La Buena Mesa")

    # Crear productos
    producto1 = Producto("Pizza Margarita", 9.5, 10, True)
    producto2 = Producto("Jugo de Naranja", 2.0, 20, True)

    # Crear clientes
    cliente1 = Cliente("Ana Pérez", 31, False)
    cliente2 = Cliente("Carlos Gómez", 40, True)

    # Agregar al restaurante
    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)
    restaurante.agregar_cliente(cliente1)
    restaurante.agregar_cliente(cliente2)

    # Mostrar información
    restaurante.mostrar_productos()
    restaurante.mostrar_clientes()

if __name__ == "__main__":
    main()
