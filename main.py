def sumar(numero1: int, numero2: int) -> int:
    """
    Suma dos números enteros.

    Args:
        numero1 (int): Primer número a sumar.
        numero2 (int): Segundo número a sumar.

    Returns:
        int: Resultado de la suma de numero1 y numero2.
    """
    return numero1 + numero2


def restar(numero1: int, numero2: int) -> int:
    """
    Resta dos números enteros.

    Args:
        numero1 (int): Número al que se le resta.
        numero2 (int): Número que se va a restar.

    Returns:
        int: Resultado de la resta de numero1 menos numero2.
    """
    return numero1 - numero2


print(f"Suma: {sumar(1, 2)}, Resta: {restar(3, 9)}")
