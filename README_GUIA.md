# Laboratorio 7 – Guía para ejecutar y tomar evidencias

## Antes de empezar
- Python 3 instalado.
- Git instalado.
- Apache NetBeans, JDK 17 o superior y conexión a internet (para que Maven descargue JUnit 5).

## Python en Visual Studio Code
Abre la carpeta raíz `Lab7_Entrega` en VS Code y usa Terminal → New Terminal.

### Refactorización
```bash
python Python_Refactor/figuras.py
```

### TDD – pruebas de números primos
```bash
python -m unittest discover -s Python_TDD -v
```
Resultado esperado: 4 pruebas OK.

### SOLID – ejecutar programa
```bash
python Python_SOLID/main_solid.py
```

### SOLID – pruebas
```bash
python -m unittest discover -s Python_SOLID -v
```
Resultado esperado: 2 pruebas OK.

## Java en Apache NetBeans
1. File → Open Project → selecciona `Lab7_Calidad` (la carpeta que contiene `pom.xml`).
2. Espera a que Maven descargue dependencias.
3. Ejecuta `Main.java` con clic derecho → Run File.
4. Clic derecho en el proyecto → Test (Alt+F6) para ejecutar JUnit.

## Capturas
1. VS Code: ejecución de `Python_Refactor/figuras.py`.
2. VS Code: 4 pruebas TDD aprobadas.
3. VS Code: ejecución SOLID con Elipse.
4. VS Code: 2 pruebas SOLID aprobadas.
5. NetBeans: salida de `Main.java`.
6. NetBeans: resultados JUnit.
7. Git: `git log --oneline --graph --all` y `git status`.
8. GitHub: repositorio con archivos publicados.

En Windows, usa `Win + Shift + S` y pega cada captura en Word con `Ctrl + V`. No uses imágenes simuladas como evidencia.

## Git
Desde la carpeta raíz del proyecto:
```bash
git init
git add .
git commit -m "feat: agregar solucion del laboratorio 7"
git branch -M main
git remote add origin https://github.com/limayung98-ux/lab7-calidad-codigo.git
git push -u origin main
```
