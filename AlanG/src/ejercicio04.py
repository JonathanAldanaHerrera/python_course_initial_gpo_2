import time
'''
Decoradores
'''

def decorador(func):
    def envoltura():
        print("Inicio")
        func()
        print("Final")
        return envoltura
    
@decorador
def saludar():
    print("Hola mundo")

saludar()

#Decordor con args y kwargs
def decorador(func):
    def envoltura(*args, **kwargs):
        print(f"Inicio con args  {args} y kwargs {kwargs}")
        func 
