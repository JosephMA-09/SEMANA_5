# Sistema Básico de Gestión de Restaurante

**Autor:** Joseph Bolívar Montoya Arias

Este proyecto demuestra el uso de Programación Orientada a Objetos en Python para representar un sistema básico de restaurante.  

## 📂 Estructura del proyecto

restaurante_app/
├── modelos/
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   └── restaurante.py
└── main.py


### 🛠️ Clases y tipos de datos
- **Producto**: `nombre (str)`, `precio (float)`, `cantidad (int)`, `disponible (bool)`
- **Cliente**: `nombre (str)`, `edad (int)`, `vip (bool)`
- **Restaurante**: administra listas de productos y clientes.

#### ✨ Reflexión
El uso de identificadores descriptivos, tipos de datos adecuados y listas permite organizar mejor el código, hacerlo más legible y modular. Separar responsabilidades en diferentes archivos facilita el mantenimiento y la comprensión del sistema.