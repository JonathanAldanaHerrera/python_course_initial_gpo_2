# comentarios en linea

'''
comentarios en bloque
Que puede ser multilinea
comilla simple

'''

#tipos de dato

mi_variable: int = 10
print(type(mi_variable))
mi_variable: float = 10.5
print(type(mi_variable))
mi_variable: str = "Hola mundo"
print(type(mi_variable))
mi_variable: bool = True
print(type(mi_variable))


#Estructuras de datos
#Listas

mi_lista: list = [1,2,3, "hola", True, 4.5]
print(type(mi_lista))

#Tuplas
mi_tuple: tuple = (1,2,3)
print(type(mi_tuple))

#Diccionarios
mi_diccionario: dict = {"clave1": "valor1", "clave2": "valor2"}

#Sets
mi_set: set = {1,2,3}


'''
compresiones

'''

cuadrados: list = [x**2 for x in range(10)]
print(cuadrados)

