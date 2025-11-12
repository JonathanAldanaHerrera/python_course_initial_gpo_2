'''
Inyector de dependencias
'''

class ServiceEmail:
    def enviar_email(self, mensaje):
        print(f"Enviando email con mensaje: {mensaje}")


class Notificador:
    def __init__(self, service: ServiceEmail):
        # Inyección de dependencia: el servicio se pasa desde fuera
        self.service = service

    def notificar(self, mensaje: str):
        # Llamamos al método del servicio inyectado
        self.service.enviar_email(mensaje)


# Se crea la instancia del servicio
servicio_email = ServiceEmail()

# Se inyecta en el notificador
notificador = Notificador(servicio_email)

# Se usa el notificador
notificador.notificar("Contenido del correo")
