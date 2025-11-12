import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))
from AlanG.src.ejercicio11 import Notificador
 
def test_enviar():
    notifica=Notificador()
    msj =notifica.enviar_mensaje("Alan")
    assert "Alan" in msj

def test_cancelar():
    notifica=Notificador()
    msj= notifica.cancelar("Alan Cancelada")
    assert "Alan" in msj

