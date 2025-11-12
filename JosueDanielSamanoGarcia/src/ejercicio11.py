
from dataclasses import dataclass
from typing import List

@dataclass
class Motor:
    tipo: str
        
@dataclass
class Rueda:
    tamano: int
        
@dataclass
class Coche:
    marca: str
    motor: Motor
    ruedas: List[Rueda]
        
    def __str__(self):
        return f"Coche con motor {self.motor.tipo} y {len(self.ruedas)} número de ruedas {len(self.ruedas)}."
        
auto_uno = Coche("Toyota", Motor("V8"), [Rueda(16), Rueda(16), Rueda(16), Rueda(16)])
print(auto_uno)