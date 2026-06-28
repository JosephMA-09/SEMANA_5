class Cliente:
    def __init__(self, nombre: str, edad: int, vip: bool):
        self.nombre = nombre
        self.edad = edad
        self.vip = vip

    def __str__(self) -> str:
        tipo = "VIP" if self.vip else "Regular"
        return f"Cliente: {self.nombre}, Edad: {self.edad}, Tipo: {tipo}"
    