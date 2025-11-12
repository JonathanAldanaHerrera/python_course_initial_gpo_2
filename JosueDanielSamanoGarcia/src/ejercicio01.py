# Comentario en línea

'''  Comentarios multilínea '''

# Tipos de datos

mi_variable:int = 10
mi_variable_flotante:float = 10.5
mi_variable_cadena:str = "Hola, Mundo!"
mi_variable_booleana:bool = True

print(type(mi_variable))
print(type(mi_variable_flotante))
print(type(mi_variable_cadena))
print(type(mi_variable_booleana))

# Estructuras de datos

# Listas
mi_lista:list = [1, 2, 3, 4, 5]
print("Mi lista antes de la modificación:", mi_lista)
mi_lista[2] = 4
print("Mi lista después de la modificación:", mi_lista)
print(type(mi_lista))

# Tuplas
mi_tupla:tuple = (1, 2, 3, 4, 5)
print(type(mi_tupla))

# Diccionarios
mi_diccionario:dict = {"nombre": "Josué", "edad": 36, "ciudad": "Moroleón"}
print("Mi diccionario antes de la modificación:", mi_diccionario)

# Sets
mi_set:set = {1, 2, 3, 4, 5}
print(type(mi_set))

# f-strings
nombre:str = "Josué"
print(f"Hola, {nombre}! Bienvenido a Python.")

# Compresiones
cuadrados_lista:list = [x**2 for x in range(10)]
print("Cuadrados usando lista por comprensión:", cuadrados_lista)