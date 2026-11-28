"""Utilidades para numeros primos."""
import math


def es_primo(n):
    """Devuelve True si n es un numero primo."""
    if not isinstance(n, int):
        raise TypeError("n debe ser un entero")
    if n < 2:
        return False
    limite = math.isqrt(n)
    return all(n % divisor != 0 for divisor in range(2, limite + 1))
