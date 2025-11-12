from src.ejercicio12 import Notificador

def test_enviar():
    notificador = Notificador()
    mensaje = "Hola, este es un mensaje de prueba."
    resultado = notificador.notificar(mensaje)

    assert resultado == mensaje
    
def test_cancelar():
    notificador = Notificador()
    mensaje = "Hola, este es un mensaje de prueba."
    resultado = notificador.cancelar(mensaje)

    assert resultado == f"Notificación cancelada: {mensaje}"