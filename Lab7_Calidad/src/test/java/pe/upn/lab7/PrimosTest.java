package pe.upn.lab7;

import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;
import org.junit.jupiter.api.Test;

class PrimosTest {
    @ParameterizedTest
    @ValueSource(ints = {2, 3, 5, 7, 11, 97})
    void numerosPrimos(int n) {
        assertTrue(Primos.esPrimo(n));
    }

    @ParameterizedTest
    @ValueSource(ints = {4, 6, 9, 15, 100})
    void numerosCompuestos(int n) {
        assertFalse(Primos.esPrimo(n));
    }

    @ParameterizedTest
    @ValueSource(ints = {-7, 0, 1})
    void casosLimite(int n) {
        assertFalse(Primos.esPrimo(n));
    }

    @Test
    void primoGrandeSinDesbordamiento() {
        assertTrue(Primos.esPrimo(2147483647));
    }
}
