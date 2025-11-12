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
        print(f"Coche con motor {self.motor.tipo} y {len(self.ruedas)} número de ruedas {len(self.ruedas)}.")
        
auto_uno = Coche("Toyota", Motor("V8"), [Rueda(16), Rueda(16), Rueda(16), Rueda(16)])
auto_uno.descripcion()