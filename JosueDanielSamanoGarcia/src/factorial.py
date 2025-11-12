def factorial(n):
    """Genera el factorial desde 1! hasta n!."""
    factorial = 1
    for i in range(1, n + 1):
        factorial *= i
        yield factorial

for valor in factorial(6):
    print(valor, end=" ")
