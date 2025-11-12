class CustomError(Exception):
  """Clase de error ersonalizada"""
pass

try:
    numero_entero = 0
    resultado = 10/ numero_entero
except Exception as e:
    print(f"Error: {e}")
else:
    print(f"Resultado correcto: {resultado}")
finally:
    print("Ejecucion finalizada")