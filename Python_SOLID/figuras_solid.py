"""Figuras geometricas aplicando SRP y Open/Closed."""
import math
from abc import ABC, abstractmethod


class Figura(ABC):
    """Abstraccion: toda figura sabe calcular su propia area (SRP)."""

    @abstractmethod
    def area(self):
        ...


class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return math.pi * self.radio ** 2


class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura


class Triangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura / 2


class CalculadoraAreas:
    """Trabaja con la abstraccion Figura: cerrada a modificacion (OCP, DIP)."""

    def area_total(self, figuras):
        return sum(figura.area() for figura in figuras)
