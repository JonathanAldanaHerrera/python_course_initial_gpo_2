'''
Args y kwargs

'''

# args: argumentos posicionales

def procesar_datos(*args):
    print(f"Argumentos posicionales recibidos: {args}")

mi_tupla = (2,3,4)


procesar_datos(2,3,4)

#kwargs: argumentos nombrados

def saludos_dinamicos(**kwargs) -> None:
    print(f"Argumentos nombrados recibidos: {kwargs}")

saludos_dinamicos(nombre="Alan", edad = 33)


#Generadores: Para manejar grandes volumenes de datos, utilizan yield en lugar de return

def generador_datos(limite: int ):
    '''Generador que produce numeros a un limite dado'''
    for num in range(limite):
        print(f"Bucle en posicion {num}")
        yield num 
        print("fin del generador")

print("Uso de generador")
print(type(generador_datos))
generador = generador_datos(5)

for item in generador:
    print(f"Valor generado: {item}")


'''
Fibonacci

'''

def fibonacci(n: int):
    """Generador de la serie Fibonacci hasta n términos."""
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


for num in fibonacci(10):
    print(num, end=" ")
