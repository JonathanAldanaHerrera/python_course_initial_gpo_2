class Producto:
    def __init__(self, nombre: str, precio: float):
        self._nombre = nombre
        self._precio = precio
        
    @property
    def nombre(self: str) -> str:
        return self._nombre
    
    @nombre.setter
    def nombre(self: str, valor: str) -> None:
        self._nombre = valor
    
    @property
    def precio(self: float) -> float:
        return self._precio
    
    @precio.setter
    def precio(self: float, valor: float) -> None:
        self._precio = valor

producto = Producto("Laptop", 1500)
print(f"Producto: {producto.nombre}, Precio: ${producto.precio}")

producto = Producto("Laptops", 1800)
print(f"Producto: {producto.nombre}, Precio: ${producto.precio}")