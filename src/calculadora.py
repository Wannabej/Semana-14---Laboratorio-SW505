def suma(a: float, b: float) -> float:
    """Devuelve la suma de dos números.

    Args:
        a: Primer sumando.
        b: Segundo sumando.

    Returns:
        Resultado de la suma.
    """
    return a + b


def resta(a: int, b: int) -> int:
    """Devuelve la resta de dos enteros.

    Args:
        a: Minuendo.
        b: Sustraendo.

    Returns:
        Resultado de la resta.
    """
    return a - b


def potencia(a: float, b: float) -> float:
    """Calcula a elevado a la potencia b.

    Args:
        a: Base.
        b: Exponente.

    Returns:
        Resultado de elevar a la potencia b.
    """
    return a**b


def division(a: float, b: float) -> float:
    """Divide dos números validando que el divisor no sea cero.

    Args:
        a: Dividendo.
        b: Divisor (distinto de cero).

    Returns:
        Cociente de a entre b.

    Raises:
        ValueError: Si b es igual a 0.
    """
    if b == 0:
        raise ValueError("No se puede dividir entre cero.")
    return a / b


def calcular(x: int) -> int:
    """Aplica una transformación simple según el rango de x.

    Args:
        x: Número entero de entrada.

    Returns:
        0 si x <= 0, x * 2 si x > 10, o x + 1 en otro caso.
    """
    if x <= 0:
        return 0
    if x > 10:
        return x * 2
    return x + 1


def multiplica(a: float, b: float) -> float:
    """Devuelve el producto de dos números.

    Args:
        a: Primer factor.
        b: Segundo factor.

    Returns:
        Producto de a y b.
    """
    return a * b
