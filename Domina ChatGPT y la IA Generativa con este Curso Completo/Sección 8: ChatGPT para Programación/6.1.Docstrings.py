#CÓDIGO SIN DOCSTRINGS Y COMENTARIOS

def calcular_descuento(precio, porcentaje):
    return precio - (precio * porcentaje / 100)

#"AÑADE DOCSTRING A ESTE CÓDIGO EN PYTHON SIGUIENDO EL ESTÁNDAR DE DOCUMENTACIÓN DE PEP 257"

def calcular_descuento(precio, porcentaje):
    """
    Calcula el precio final después de aplicar un descuento.

    Parámetros:
    precio (float): Precio original del producto.
    porcentaje (float): Porcentaje de descuento a aplicar.

    Retorna:
    float: Precio final después del descuento.
    """
    return precio - (precio * porcentaje / 100)
