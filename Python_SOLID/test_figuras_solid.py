import math
import unittest
from figuras_solid import Circulo, Rectangulo, Triangulo, CalculadoraAreas
from nueva_figura import Elipse


class TestFiguras(unittest.TestCase):
    def test_areas(self):
        self.assertAlmostEqual(Circulo(3).area(), math.pi * 9)
        self.assertEqual(Rectangulo(4, 5).area(), 20)
        self.assertEqual(Triangulo(6, 2).area(), 6)

    def test_nueva_figura_sin_modificar_calculadora(self):
        self.assertAlmostEqual(Elipse(4, 2).area(), 8 * math.pi)
        total = CalculadoraAreas().area_total([Rectangulo(2, 3), Elipse(1, 1)])
        self.assertAlmostEqual(total, 6 + math.pi)


if __name__ == "__main__":
    unittest.main()
