def fibonacci(n: int):
    """Genera la serie de Fibonacci hasta n términos."""
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b
        
for numero in fibonacci(10):
    print(numero, end=" ")
