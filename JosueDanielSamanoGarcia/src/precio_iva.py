def calcular_precio_con_iva(precio: float, iva: float = 0.16) -> float:
    """Calcula el precio con IVA incluido.

    Args:
        precio (float): Precio sin IVA.
        iva (float, optional): Tasa de IVA. Por defecto es 0.16 (16%).

    Returns:
        float: Precio con IVA incluido.
    """
    return precio * (1 + iva)

print(calcular_precio_con_iva(100))