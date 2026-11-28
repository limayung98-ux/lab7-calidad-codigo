from figuras_solid import Circulo, Rectangulo, Triangulo, CalculadoraAreas
from nueva_figura import Elipse

figuras = [Rectangulo(4, 5), Circulo(3), Triangulo(6, 2), Elipse(4, 2)]
for f in figuras:
    print(f"{type(f).__name__:<10} area = {f.area():.2f}")
print(f"Area total = {CalculadoraAreas().area_total(figuras):.2f}")
