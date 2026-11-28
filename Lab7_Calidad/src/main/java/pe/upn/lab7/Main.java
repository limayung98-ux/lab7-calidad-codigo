package pe.upn.lab7;

import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<Figura> figuras = List.of(
                new Rectangulo(4, 5),
                new Circulo(3),
                new Triangulo(6, 2),
                new Elipse(4, 2));

        for (Figura figura : figuras) {
            System.out.printf("%-12s area = %.2f%n",
                    figura.getClass().getSimpleName(), figura.area());
        }
        System.out.printf("Area total = %.2f%n", new CalculadoraAreas().areaTotal(figuras));
        System.out.println("97 es primo? " + Primos.esPrimo(97));
    }
}
