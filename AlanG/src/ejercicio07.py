class Producto:
    """Clase Producto: Almacena el nombre y precio de un artículo"""

    def __init__(self, nombre: str):
        """Constructor de la clase Producto"""
        self.nombre = nombre  # usa el setter internamente

    @property
    def nombre(self) -> str:
        """Permite acceder a la propiedad nombre de manera segura"""
        return self._nombre

    @nombre.setter
    def nombre(self, nuevo_nombre: str):
        """Valida y asigna el nombre del producto"""
        if len(nuevo_nombre) < 1:
            raise ValueError("El nombre no puede estar vacío")
        self._nombre = nuevo_nombre  # aquí se guarda el valor validado


# Ejemplo de uso
producto = Producto("Lap")
print(f"El nombre del producto es: {producto.nombre}")

producto.nombre = "Laptop"
print(f"El nombre del producto es: {producto.nombre}")
