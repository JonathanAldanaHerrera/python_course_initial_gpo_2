# Decoradores

def decorador(funcion): 
    def envoltura(*args, **kwargs): 
        print(f"Inicio con args: {args}, kwargs: {kwargs}")
        funcion(*args, **kwargs)
        print("Fin de mi decorador")
    return envoltura

@decorador  
def sumar(n1: int, n2: int) -> None: 
    print(f"La suma es: {n1 + n2}")

sumar(5, 7)

def execution_time_decorator(funcion):
    import time
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = funcion(*args, **kwargs)
        end_time = time.time()
        print(f"Tiempo de ejecución de {funcion.__name__}: {end_time - start_time} segundos")
        return result
    return wrapper

@execution_time_decorator
def calcular_factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        resultado = 1
        for i in range(2, n + 1):
            resultado *= i
        return resultado
    
print(calcular_factorial(5))