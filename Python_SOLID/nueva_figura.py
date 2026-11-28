"""Se AGREGA una figura nueva en un archivo aparte, sin tocar figuras_solid.py."""
import math
from figuras_solid import Figura


class Elipse(Figura):
    def __init__(self, semieje_a, semieje_b):
        self.semieje_a = semieje_a
        self.semieje_b = semieje_b

    def area(self):
        return math.pi * self.semieje_a * self.semieje_b
