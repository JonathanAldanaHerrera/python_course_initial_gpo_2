class Animal:
    def __init__(self, nombre: str):
        self.nombre = nombre
    
    def hablar(self):
        print("Hacer un sonido")
        
class Perro(Animal):
    def __init__(self, nombre: str = "Perro"):
        super().__init__(nombre)
    
    def hablar(self):
        print("Guau Guau")

perro = Perro()
perro.hablar()
print(perro.nombre)