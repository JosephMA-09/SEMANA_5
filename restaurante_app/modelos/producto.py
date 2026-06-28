class Producto:
    def __init__(self, nombre: str, precio: float, cantidad: int, disponible: bool):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad
        self.disponible = disponible

    def __str__(self) -> str:
        estado = "Disponible" if self.disponible else "No disponible"
        return f"{self.nombre} - ${self.precio:.2f} ({self.cantidad} unidades) [{estado}]"
    