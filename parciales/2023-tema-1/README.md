# Matemática II · Primer parcial · 2023 · Tema 1

[← Volver al índice](../../README.md) · [Descargar en PDF](2023-tema-1.pdf)

Modelo histórico UNAHUR. Fuente de referencia: Primer parcial Matemática II 755, Tema 1, 2023. Incluye contenidos que no pertenecen estrictamente a Álgebra Lineal.. Consignas abreviadas/reformuladas; no se adjunta el original.

> Material de estudio no oficial, elaborado con asistencia de IA. Las consignas se reformulan.

---

### Ejercicio 1

Invertir $`\begin{bmatrix}0 & 0 & 1 \\ 0 & 1 & 1 \\ 1 & 1 & 1\end{bmatrix}`$ mediante Gauss–Jordan y calcular det por la primera columna.

<details>
<summary><b>Ver solución</b></summary>

Determinante: -1. Reducimos $`\begin{bmatrix}0 & 0 & 1 & 1 & 0 & 0 \\ 0 & 1 & 1 & 0 & 1 & 0 \\ 1 & 1 & 1 & 0 & 0 & 1\end{bmatrix}`$ por F1 ↔ F3; F1 ← F1 − (1)F2; F2 ← F2 − (1)F3. Obtenemos $`\begin{bmatrix}1 & 0 & 0 & 0 & -1 & 1 \\ 0 & 1 & 0 & -1 & 1 & 0 \\ 0 & 0 & 1 & 1 & 0 & 0\end{bmatrix}`$. **Inversa:** $`\begin{bmatrix}0 & -1 & 1 \\ -1 & 1 & 0 \\ 1 & 0 & 0\end{bmatrix}`$. Se verifica AA⁻¹=I.

Expandiendo por la primera columna queda el menor de (3,1): det[[0,1],[1,1]]=−1. det A=−1.

</details>

---

### Ejercicio 2

Clasificar según α: 2x+2y+αz=1, 2x+αy+8z=3; dar solución de los casos posibles.

<details>
<summary><b>Ver solución</b></summary>

F₂−F₁ da (α−2)y+(8−α)z=2. Es imposible anular ambos coeficientes simultáneamente (α no puede ser 2 y 8 a la vez). Rango siempre 2, con 3 incógnitas: **SCI para todo α**, nunca SI ni SCD. Para α=2: **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}2 & 2 & 2 & 1 \\ 2 & 2 & 8 & 3\end{bmatrix}`$ → $`\begin{bmatrix}1 & 1 & 0 & \frac{1}{6} \\ 0 & 0 & 1 & \frac{1}{3}\end{bmatrix}`$.

Operaciones: F1 ← F1/(2); F2 ← F2 − (2)F1; F2 ← F2/(6); F1 ← F1 − (1)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=3. **SCI**. Solución: $`\left( \frac{1}{6} - x_{2}, \  x_{2}, \  \frac{1}{3}\right)`$. Variables libres: x_2. Se verifica sustituyendo en las ecuaciones originales. Geométricamente una recta.

</details>

---

### Ejercicio 3

A de orden 3 satisface F₁+F₂=F₃. Decidir compatibilidad para b=(1,2,4) e inversibilidad.

<details>
<summary><b>Ver solución</b></summary>

La tercera ecuación tiene la misma izquierda que la suma de las dos primeras, pero 1+2≠4. SI. Las filas son LD: det A=0, no invertible.

</details>

---

### Ejercicio 4

Resolver 18x≡30 (mód 42).

<details>
<summary><b>Ver solución</b></summary>

mcd(18,42)=6 divide 30. Dividiendo: 3x≡5 (mód 7); inverso de 3 es 5, entonces x≡4 (mód 7). Módulo 42: 4,11,18,25,32,39. Cada residuo satisface la congruencia.

</details>

---

### Ejercicio 5

Demostrar por inducción la divisibilidad por 11 de 3^(2n+2)+2^(6n+1).

<details>
<summary><b>Ver solución</b></summary>

Base n=0: 9+2=11 (si ℕ empieza en 1, también vale). Hipótesis Sₙ divisible por 11. Sₙ₊₁=9·3^(2n+2)+64·2^(6n+1)=9Sₙ+55·2^(6n+1), ambos múltiplos de 11. Concluye por inducción.

</details>
