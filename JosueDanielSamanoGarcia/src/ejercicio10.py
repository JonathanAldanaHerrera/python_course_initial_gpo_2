class Procesador:
    def __init__(self, marca: str, nucleos: int):
        self.marca = marca
        self.nucleos = nucleos
        
class Memoria:
    def __init__(self, tamanio: int, velocidad: float):
        self.tamanio = tamanio
        self.velocidad = velocidad

class Computadora:
    def __init__(self, procesador: Procesador, memoria: Memoria):
        self.procesador = procesador
        self.memoria = memoria
        
    def descripcion(self):
        print(f"Computadora con procesador {self.procesador.marca} de {self.procesador.nucleos} núcleos y memoria de {self.memoria.tamanio}GB a {self.memoria.velocidad}GHz.")
        
pc_uno = Computadora(Procesador("Intel", 8), Memoria(16, 3.5))
pc_uno.descripcion()