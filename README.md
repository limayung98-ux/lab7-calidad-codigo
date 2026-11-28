# lab7-calidad-codigo

## Laboratorio 7 – Tópicos Avanzados y Calidad de Código

El repositorio contiene el desarrollo en Python y Java:

- `Python_Refactor/`: refactorización de cálculo de áreas.
- `Python_TDD/`: función para determinar números primos y pruebas unitarias.
- `Python_SOLID/`: figuras geométricas, calculadora extensible y pruebas.
- `Lab7_Calidad/`: proyecto Java con Maven y pruebas JUnit 5.
- `README_GUIA.md`: instrucciones para ejecutar los programas y tomar capturas.
- `.gitignore`: exclusión de archivos temporales y cachés.

### Ejecución rápida en Python

Desde la raíz del repositorio:

```bash
python Python_Refactor/figuras.py
python -m unittest discover -s Python_TDD -v
python Python_SOLID/main_solid.py
python -m unittest discover -s Python_SOLID -v
```

Para abrir el proyecto Java, en Apache NetBeans selecciona **File → Open Project** y elige la carpeta `Lab7_Calidad` que contiene `pom.xml`. Consulta `README_GUIA.md` para los pasos y las evidencias.
