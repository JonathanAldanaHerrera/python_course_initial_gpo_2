from abc import ABC, abstractmethod

#Inyección de dependencias mediante el constructor

class ServiceEmail:
    def send_email(self, message: str) -> None:
        print(f"Email enviado - {message}")

class Notificador:
    def __init__(self, service: ServiceEmail) -> None:
        self.service = service
        
    def notify(self, message: str) -> None:
        self.service.send_email(message)
        
notificador = Notificador(ServiceEmail())
notificador.notify("Tarea completada con éxito")

# Inyección de dependencias mediante un método setter

class ServiceSMS:
    def send_email(self, message: str) -> None:
        print(f"SMS enviado - {message}")

class Notificador2:
    def set_service_sms(self, service: ServiceSMS) -> None:
        self.service = service
        
    def notify(self, message: str) -> None:
        self.service.send_email(message)
        
notificador = Notificador2()
notificador.set_service_sms(ServiceSMS())
notificador.notify("Tarea completada con éxito")

# Inyección de dependencias mediante interfaces

class MotorBase(ABC):
    @abstractmethod
    def engine(self) -> None:
        pass
    
class MotorElectrico(MotorBase):
    def engine(self) -> None:
        print("Motor eléctrico encendido")
        
class MotorGasolina(MotorBase):
    def engine(self) -> None:
        print("Motor de gasolina encendido")
        
class Automovil:
    def __init__(self, motor: MotorBase) -> None:
        self.motor = motor
        
    def arrancar(self) -> None:
        self.motor.engine()
        
auto_electrico = Automovil(MotorElectrico())
auto_electrico.arrancar()

auto_gasolina = Automovil(MotorGasolina())
auto_gasolina.arrancar()

