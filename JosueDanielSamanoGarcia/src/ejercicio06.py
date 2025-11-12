import logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S')

# logging.debug('Inicio del programa')
# logging.info('Este es un mensaje informativo')
# logging.warning('Este es un mensaje de advertencia')
# logging.error('Este es un mensaje de error')

class CustomError(Exception):
    """Una excepción personalizada para demostrar el manejo de errores."""
    pass 

def funcion_con_error(n1: int) -> None:
    if n1 < 0:
        raise CustomError("Error: no puede ser menor que 0.")
    print(f"El número es correct: {n1}")

try:
    funcion_con_error(-5)
except Exception as e:
    logging.error(f"Ocurrió un error: {e}")
else:
    logging.info("Ejeucución sin errores.")
finally:
    logging.info("Fin del bloque try-except.")