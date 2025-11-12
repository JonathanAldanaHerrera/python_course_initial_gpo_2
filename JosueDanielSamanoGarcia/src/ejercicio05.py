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
    print(f"Ocurrió un error: {e}")
else:
    print("Ejeucución sin errores.")
finally:
    print("Fin del bloque try-except.")