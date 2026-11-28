package pe.upn.lab7;

public final class Primos {
    private Primos() {
    }

    /** Devuelve true si n es un numero primo. */
    public static boolean esPrimo(int n) {
        if (n < 2) {
            return false;
        }
        for (int divisor = 2; (long) divisor * divisor <= n; divisor++) {
            if (n % divisor == 0) {
                return false;
            }
        }
        return true;
    }
}
