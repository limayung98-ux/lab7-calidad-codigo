package pe.upn.lab7;

import java.util.List;

public class CalculadoraAreas {
    public double areaTotal(List<? extends Figura> figuras) {
        return figuras.stream().mapToDouble(Figura::area).sum();
    }
}
