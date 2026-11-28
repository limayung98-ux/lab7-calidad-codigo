"""Calculo de areas de figuras geometricas (version refactorizada)."""
import math


def area_circulo(radio):
    return math.pi * radio ** 2


def area_rectangulo(base, altura):
    return base * altura


def area_triangulo(base, altura):
    return base * altura / 2


if __name__ == "__main__":
    print(f"Rectangulo 4x5: {area_rectangulo(4, 5)}")
    print(f"Circulo r=3: {area_circulo(3):.2f}")
    print(f"Triangulo 6x2: {area_triangulo(6, 2)}")
