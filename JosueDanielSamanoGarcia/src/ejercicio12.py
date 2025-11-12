class Notificador:
    def notificar(self, mensaje: str) -> str:
        return mensaje
    
    def cancelar(self, mensaje: str) -> str:
        return f"Notificación cancelada: {mensaje}"