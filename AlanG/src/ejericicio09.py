'''
Modelado de objetos mediante composicion y herencia

'''

class Motor:
    def __init__(self, tipo: str):
        self.tipo = tipo

class Rueda:
    def __init__(self, tamano: int):
        self.tamano = tamano

class Coche:
    def __init__(self, marca: str, motor: Motor, ruedas: list[Rueda]):
        self.marca = marca
        self.motor = motor
        self.ruedas = ruedas

    def descripcion(self):
        print(f"coche marca: {self.marca}")
        print(f"tipo de motor: {self.motor.tipo}")
        print(f"Numero de ruedas {len(self.ruedas)}")

class Coche(
    marca="vm"
)


