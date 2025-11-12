# Inyección manual de dependencias mediante el constructor

class Contenedor:
    def __init__(self):
        self.registro = {}
        
    def registrar(self, nombre, proveedor):
        self.registro[nombre] = proveedor
        
    def resolver(self, nombre):
        return self.registro[nombre]()
    
class Logger:
    def info(self, mensaje):
        print(f"[INFO]: {mensaje}")
        
class Servicio:
    def __init__(self, logger: Logger):
        self.logger = logger
        
    def procesar_datos(self):
        self.logger.info("Datos procesados correctamente.")
        
container = Contenedor()
container.registrar("logger", Logger)
container.registrar("servicio", lambda: Servicio(container.resolver("logger")))

service = container.resolver("servicio")
service.procesar_datos()