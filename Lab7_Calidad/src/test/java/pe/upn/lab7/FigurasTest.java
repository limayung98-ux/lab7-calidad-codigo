package pe.upn.lab7;

import static org.junit.jupiter.api.Assertions.assertEquals;

import java.util.List;
import org.junit.jupiter.api.Test;

class FigurasTest {
    @Test
    void areasBasicas() {
        assertEquals(Math.PI * 9, new Circulo(3).area(), 1e-9);
        assertEquals(20, new Rectangulo(4, 5).area(), 1e-9);
        assertEquals(6, new Triangulo(6, 2).area(), 1e-9);
    }

    @Test
    void nuevaFiguraSinModificarLaCalculadora() {
        assertEquals(8 * Math.PI, new Elipse(4, 2).area(), 1e-9);
        double total = new CalculadoraAreas().areaTotal(List.of(new Rectangulo(2, 3), new Elipse(1, 1)));
        assertEquals(6 + Math.PI, total, 1e-9);
    }
}
