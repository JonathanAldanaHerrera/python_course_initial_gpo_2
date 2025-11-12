# Funciones
def saludar() -> None:
    """Función que devuelve un saludo personalizado."""
    return f"Hola, Josué!"

print(saludar())

def saludar(nombre: str) -> None:
    """Función que recibe un nombre y devuelve un saludo personalizado."""
    return f"Hola, {nombre}!"

print(saludar("Josué"))

# Lambdas
sumar = lambda x, y: x + y
print(f"La suma de 5 y 3 es: {sumar(5, 3)}")

# Maps
numeros:list = [1, 2, 3, 4, 5]
cuadrados_map:list = list(map(lambda x: x**2, numeros))
print("Cuadrados usando map:", cuadrados_map)

# Filters
numeros_pares:list = list(filter(lambda x: x % 2 == 0, numeros))
print("Números pares usando filter:", numeros_pares)