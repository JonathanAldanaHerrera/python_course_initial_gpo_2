from dependency_injector import containers, providers

class Logger:
    def info(self, mensaje):
        print(f"[INFO]: {mensaje}")
        
class Servicio:
    def __init__(self, logger: Logger):
        self.logger = logger
        
    def procesar_datos(self):
        self.logger.info("Datos procesados correctamente.")
        
class Container(containers.DeclarativeContainer):
    logger = providers.Singleton(Logger)
    servicio = providers.Factory(Servicio, logger=logger)
    
    
container = Container()
service = container.servicio()
service.procesar_datos()