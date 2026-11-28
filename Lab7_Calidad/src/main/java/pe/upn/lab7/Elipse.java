package pe.upn.lab7;

/** Figura NUEVA: se agrega sin modificar ninguna clase existente (OCP). */
public class Elipse implements Figura {
    private final double semiejeA;
    private final double semiejeB;

    public Elipse(double semiejeA, double semiejeB) {
        this.semiejeA = semiejeA;
        this.semiejeB = semiejeB;
    }

    @Override
    public double area() {
        return Math.PI * semiejeA * semiejeB;
    }
}
