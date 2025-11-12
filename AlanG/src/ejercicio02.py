'''
Funciones
'''




def saludar(nombre: str = "Jona") -> None:
    '''Funcion para saludar a una persona'''
    print(f"hola, {nombre}")

saludar()
saludar("Alan")

'''
Lambdas

'''

sumar = lambda num_1, num_2: num_1 + num_2 

resultados: int = sumar(5,3)
print(f"El resultado de la suma es: {resultados}")


'''
Maps

'''

print(list(map(lambda num_1 : num_1 ** 2, range(5))))


'''
Filters

'''

print(list(filter(lambda x: x % 2 == 0, range(10))))



'''
Ejericicio simulacion de precio final

'''
def calcular_precio_final(precio_base, iva):
    """Calcula el precio final con IVA aplicado"""
    precio_final = precio_base + (precio_base * iva / 100)
    return round(precio_final, 2)

print(calcular_precio_final(26.5, 16))