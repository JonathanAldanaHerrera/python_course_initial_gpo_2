# Args y Kwargs

# args: argumentos posicionales
def funcion_args(*args) -> None:
    """Función que recibe un número variable de argumentos posicionales y los imprime."""
    for arg in args:
        print(f"Argumento: {arg}")
        
funcion_args(1, 2, 3, "Hola", True)

# kwargs: argumentos con nombre
def funcion_kwargs(**kwargs) -> None:
    """Función que recibe un número variable de argumentos con nombre y los imprime."""
    for key, value in kwargs.items():
        print(f"{key}: {value}")
        
funcion_kwargs(nombre="Josué", edad=36, ciudad="Moroleón")

# Generadores
def generador_numeros(n: int):
    """Generador que produce números del 0 al n-1."""
    for i in range(n):
        yield i
        
for numero in generador_numeros(5):
    print(f"Número generado: {numero}")