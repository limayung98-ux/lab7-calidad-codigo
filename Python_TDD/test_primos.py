import unittest
from primos import es_primo


class TestEsPrimo(unittest.TestCase):
    def test_numeros_primos(self):
        for n in (2, 3, 5, 7, 11, 97):
            with self.subTest(n=n):
                self.assertTrue(es_primo(n))

    def test_numeros_compuestos(self):
        for n in (4, 6, 9, 15, 100):
            with self.subTest(n=n):
                self.assertFalse(es_primo(n))

    def test_casos_limite(self):
        for n in (-7, 0, 1):
            with self.subTest(n=n):
                self.assertFalse(es_primo(n))

    def test_tipo_invalido(self):
        with self.assertRaises(TypeError):
            es_primo("7")


if __name__ == "__main__":
    unittest.main()
