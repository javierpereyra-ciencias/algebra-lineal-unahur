# Unidad 6 · Autovalores, autovectores y diagonalización

[← Volver al índice](../README.md) · [Descargar en PDF](unidad-6.pdf)

Ejercicios 6.1 a 6.30 de la guía 2026. Intentá resolver cada uno antes de abrir la solución.

> Material de un estudiante, no oficial, elaborado con asistencia de IA. Las consignas están reformuladas. Puede tener errores.

---

## Lo que hay que saber

- $`\lambda`$ es **autovalor** de $`A`$ si existe un vector $`v\neq 0`$ tal que $`Av=\lambda v.`$ Ese $`v`$ es un **autovector**. En la guía aparecen como *eigenvalor* y *eigenvector*.
- **Para hallar los autovalores** se resuelve la ecuación característica $`\det(\lambda I-A)=0.`$
- **Para hallar los autovectores** se resuelve $`(A-\lambda I)v=0`$ con cada autovalor. Las soluciones forman el **autoespacio**.
- **Multiplicidad algebraica:** cuántas veces se repite la raíz. **Multiplicidad geométrica:** la dimensión del autoespacio. La geométrica nunca supera a la algebraica.
- $`A`$ de $`n\times n`$ es **diagonalizable** si hay $`n`$ autovectores independientes, es decir, si las dimensiones de los autoespacios suman $`n.`$ Entonces $`P^{-1}AP=D`$: las columnas de $`P`$ son los autovectores y $`D`$ tiene los autovalores **en el mismo orden**.

Los autovectores no son únicos: cualquier múltiplo no nulo también sirve. Acá los damos sin fracciones.

## Problemas básicos

### Ejercicio 6.1

Hallá la ecuación característica de cada matriz.

**a)** $`\begin{bmatrix}3 & 0 \\ 8 & -1\end{bmatrix}`$

**b)** $`\begin{bmatrix}10 & -9 \\ 4 & -2\end{bmatrix}`$

**c)** $`\begin{bmatrix}0 & 3 \\ 4 & 0\end{bmatrix}`$

**d)** $`\begin{bmatrix}-2 & -7 \\ 1 & 2\end{bmatrix}`$

**e)** $`\begin{bmatrix}0 & 0 \\ 0 & 0\end{bmatrix}`$

**f)** $`\begin{bmatrix}1 & 0 \\ 0 & 1\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**a)** $`\det(\lambda I - A) = \begin{vmatrix}\lambda - 3 & 0 \\ -8 & \lambda + 1\end{vmatrix}`$ = $`\left(\lambda - 3\right) \left(\lambda + 1\right).`$

**Ecuación característica:** $`\lambda^{2} - 2 \lambda - 3 = 0.`$

**b)** $`\det(\lambda I - A) = \begin{vmatrix}\lambda - 10 & 9 \\ -4 & \lambda + 2\end{vmatrix}`$ = $`\left(\lambda - 4\right)^{2}.`$

**Ecuación característica:** $`\lambda^{2} - 8 \lambda + 16 = 0.`$

**c)** $`\det(\lambda I - A) = \begin{vmatrix}\lambda & -3 \\ -4 & \lambda\end{vmatrix}`$ = $`\lambda^{2} - 12.`$

**Ecuación característica:** $`\lambda^{2} - 12 = 0.`$

**d)** $`\det(\lambda I - A) = \begin{vmatrix}\lambda + 2 & 7 \\ -1 & \lambda - 2\end{vmatrix}`$ = $`\lambda^{2} + 3.`$

**Ecuación característica:** $`\lambda^{2} + 3 = 0.`$

**e)** $`\det(\lambda I - A) = \begin{vmatrix}\lambda & 0 \\ 0 & \lambda\end{vmatrix}`$ = $`\lambda^{2}.`$

**Ecuación característica:** $`\lambda^{2} = 0.`$

**f)** $`\det(\lambda I - A) = \begin{vmatrix}\lambda - 1 & 0 \\ 0 & \lambda - 1\end{vmatrix}`$ = $`\left(\lambda - 1\right)^{2}.`$

**Ecuación característica:** $`\lambda^{2} - 2 \lambda + 1 = 0.`$

</details>

---

### Ejercicio 6.2

Hallá los autovalores de las matrices del ejercicio 6.1.

**a)** $`\begin{bmatrix}3 & 0 \\ 8 & -1\end{bmatrix}`$

**b)** $`\begin{bmatrix}10 & -9 \\ 4 & -2\end{bmatrix}`$

**c)** $`\begin{bmatrix}0 & 3 \\ 4 & 0\end{bmatrix}`$

**d)** $`\begin{bmatrix}-2 & -7 \\ 1 & 2\end{bmatrix}`$

**e)** $`\begin{bmatrix}0 & 0 \\ 0 & 0\end{bmatrix}`$

**f)** $`\begin{bmatrix}1 & 0 \\ 0 & 1\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

Son las raíces de la ecuación característica.

**a)** $`\det(\lambda I - A) = \begin{vmatrix}\lambda - 3 & 0 \\ -8 & \lambda + 1\end{vmatrix}`$ = $`\left(\lambda - 3\right) \left(\lambda + 1\right).`$

**Autovalores:** $`-1`$ (simple), $`3`$ (simple).

**b)** $`\det(\lambda I - A) = \begin{vmatrix}\lambda - 10 & 9 \\ -4 & \lambda + 2\end{vmatrix}`$ = $`\left(\lambda - 4\right)^{2}.`$

**Autovalores:** $`4`$ (doble).

**c)** $`\det(\lambda I - A) = \begin{vmatrix}\lambda & -3 \\ -4 & \lambda\end{vmatrix}`$ = $`\lambda^{2} - 12.`$

**Autovalores:** $`- 2 \sqrt{3}`$ (simple), $`2 \sqrt{3}`$ (simple).

**d)** $`\det(\lambda I - A) = \begin{vmatrix}\lambda + 2 & 7 \\ -1 & \lambda - 2\end{vmatrix}`$ = $`\lambda^{2} + 3.`$

**Autovalores:** $`- \sqrt{3} i`$ (simple), $`\sqrt{3} i`$ (simple). Los que tienen $`i`$ son complejos, no reales.

**e)** $`\det(\lambda I - A) = \begin{vmatrix}\lambda & 0 \\ 0 & \lambda\end{vmatrix}`$ = $`\lambda^{2}.`$

**Autovalores:** $`0`$ (doble).

**f)** $`\det(\lambda I - A) = \begin{vmatrix}\lambda - 1 & 0 \\ 0 & \lambda - 1\end{vmatrix}`$ = $`\left(\lambda - 1\right)^{2}.`$

**Autovalores:** $`1`$ (doble).

</details>

---

### Ejercicio 6.3

Hallá bases de los autoespacios de las matrices del ejercicio 6.1.

**a)** $`\begin{bmatrix}3 & 0 \\ 8 & -1\end{bmatrix}`$

**b)** $`\begin{bmatrix}10 & -9 \\ 4 & -2\end{bmatrix}`$

**c)** $`\begin{bmatrix}0 & 3 \\ 4 & 0\end{bmatrix}`$

**d)** $`\begin{bmatrix}-2 & -7 \\ 1 & 2\end{bmatrix}`$

**e)** $`\begin{bmatrix}0 & 0 \\ 0 & 0\end{bmatrix}`$

**f)** $`\begin{bmatrix}1 & 0 \\ 0 & 1\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

Para cada autovalor restamos $`\lambda`$ en la diagonal, reducimos y resolvemos.

**a)** $`\det(\lambda I - A) = \begin{vmatrix}\lambda - 3 & 0 \\ -8 & \lambda + 1\end{vmatrix}`$ = $`\left(\lambda - 3\right) \left(\lambda + 1\right).`$

**Autovalores:** $`-1`$ (simple), $`3`$ (simple).

**Para** $`\lambda = -1`$: $`A - \lambda I = \begin{bmatrix}4 & 0 \\ 8 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 \\ 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(0,\ 1)`$ (dimensión 1).

**Para** $`\lambda = 3`$: $`A - \lambda I = \begin{bmatrix}0 & 0 \\ 8 & -4\end{bmatrix}`$ → $`\begin{bmatrix}1 & - \frac{1}{2} \\ 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ 2)`$ (dimensión 1).

**b)** $`\det(\lambda I - A) = \begin{vmatrix}\lambda - 10 & 9 \\ -4 & \lambda + 2\end{vmatrix}`$ = $`\left(\lambda - 4\right)^{2}.`$

**Autovalores:** $`4`$ (doble).

**Para** $`\lambda = 4`$: $`A - \lambda I = \begin{bmatrix}6 & -9 \\ 4 & -6\end{bmatrix}`$ → $`\begin{bmatrix}1 & - \frac{3}{2} \\ 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(3,\ 2)`$ (dimensión 1).

**c)** $`\det(\lambda I - A) = \begin{vmatrix}\lambda & -3 \\ -4 & \lambda\end{vmatrix}`$ = $`\lambda^{2} - 12.`$

**Autovalores:** $`- 2 \sqrt{3}`$ (simple), $`2 \sqrt{3}`$ (simple).

**Para** $`\lambda = - 2 \sqrt{3}`$: Base del autoespacio: $`(- \sqrt{3},\ 2)`$ (dimensión 1).

**Para** $`\lambda = 2 \sqrt{3}`$: Base del autoespacio: $`(\sqrt{3},\ 2)`$ (dimensión 1).

**d)** $`\det(\lambda I - A) = \begin{vmatrix}\lambda + 2 & 7 \\ -1 & \lambda - 2\end{vmatrix}`$ = $`\lambda^{2} + 3.`$

**Autovalores:** $`- \sqrt{3} i`$ (simple), $`\sqrt{3} i`$ (simple). Los que tienen $`i`$ son complejos, no reales.

**Para** $`\lambda = - \sqrt{3} i`$: Base del autoespacio: $`(-2 - \sqrt{3} i,\ 1)`$ (dimensión 1).

**Para** $`\lambda = \sqrt{3} i`$: Base del autoespacio: $`(-2 + \sqrt{3} i,\ 1)`$ (dimensión 1).

**e)** $`\det(\lambda I - A) = \begin{vmatrix}\lambda & 0 \\ 0 & \lambda\end{vmatrix}`$ = $`\lambda^{2}.`$

**Autovalores:** $`0`$ (doble).

**Para** $`\lambda = 0`$: $`A - \lambda I = \begin{bmatrix}0 & 0 \\ 0 & 0\end{bmatrix}`$ → $`\begin{bmatrix}0 & 0 \\ 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ 0),`$ $`(0,\ 1)`$ (dimensión 2).

**f)** $`\det(\lambda I - A) = \begin{vmatrix}\lambda - 1 & 0 \\ 0 & \lambda - 1\end{vmatrix}`$ = $`\left(\lambda - 1\right)^{2}.`$

**Autovalores:** $`1`$ (doble).

**Para** $`\lambda = 1`$: $`A - \lambda I = \begin{bmatrix}0 & 0 \\ 0 & 0\end{bmatrix}`$ → $`\begin{bmatrix}0 & 0 \\ 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ 0),`$ $`(0,\ 1)`$ (dimensión 2).

</details>

---

### Ejercicio 6.4

Hallá la ecuación característica de cada matriz.

**a)** $`\begin{bmatrix}4 & 0 & 1 \\ -2 & 1 & 0 \\ -2 & 0 & 1\end{bmatrix}`$

**b)** $`\begin{bmatrix}3 & 0 & -5 \\ \frac{1}{5} & -1 & 0 \\ 1 & 1 & -2\end{bmatrix}`$

**c)** $`\begin{bmatrix}-2 & 0 & 1 \\ -6 & -2 & 0 \\ 19 & 5 & -4\end{bmatrix}`$

**d)** $`\begin{bmatrix}-1 & 0 & 1 \\ -1 & 3 & 0 \\ -4 & 13 & -1\end{bmatrix}`$

**e)** $`\begin{bmatrix}5 & 0 & 1 \\ 1 & 1 & 0 \\ -7 & 1 & 0\end{bmatrix}`$

**f)** $`\begin{bmatrix}5 & 6 & 2 \\ 0 & -1 & -8 \\ 1 & 0 & -2\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**a)** $`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda - 4 & 0 & -1 \\ 2 & \lambda - 1 & 0 \\ 2 & 0 & \lambda - 1\end{vmatrix}`$ = $`\left(\lambda - 3\right) \left(\lambda - 2\right) \left(\lambda - 1\right).`$

**Ecuación característica:** $`\lambda^{3} - 6 \lambda^{2} + 11 \lambda - 6 = 0.`$

**b)** $`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda - 3 & 0 & 5 \\ - \frac{1}{5} & \lambda + 1 & 0 \\ -1 & -1 & \lambda + 2\end{vmatrix}`$ = $`\lambda \left(\lambda^{2} - 2\right).`$

**Ecuación característica:** $`\lambda^{3} - 2 \lambda = 0.`$

**c)** $`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda + 2 & 0 & -1 \\ 6 & \lambda + 2 & 0 \\ -19 & -5 & \lambda + 4\end{vmatrix}`$ = $`\left(\lambda + 8\right) \left(\lambda^{2} + 1\right).`$

**Ecuación característica:** $`\lambda^{3} + 8 \lambda^{2} + \lambda + 8 = 0.`$

**d)** $`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda + 1 & 0 & -1 \\ 1 & \lambda - 3 & 0 \\ 4 & -13 & \lambda + 1\end{vmatrix}`$ = $`\left(\lambda - 2\right) \left(\lambda^{2} + \lambda + 1\right).`$

**Ecuación característica:** $`\lambda^{3} - \lambda^{2} - \lambda - 2 = 0.`$

**e)** $`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda - 5 & 0 & -1 \\ -1 & \lambda - 1 & 0 \\ 7 & -1 & \lambda\end{vmatrix}`$ = $`\left(\lambda - 2\right)^{3}.`$

**Ecuación característica:** $`\lambda^{3} - 6 \lambda^{2} + 12 \lambda - 8 = 0.`$

**f)** $`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda - 5 & -6 & -2 \\ 0 & \lambda + 1 & 8 \\ -1 & 0 & \lambda + 2\end{vmatrix}`$ = $`\left(\lambda - 3\right)^{2} \left(\lambda + 4\right).`$

**Ecuación característica:** $`\lambda^{3} - 2 \lambda^{2} - 15 \lambda + 36 = 0.`$

</details>

---

### Ejercicio 6.5

Hallá los autovalores de las matrices del ejercicio 6.4.

**a)** $`\begin{bmatrix}4 & 0 & 1 \\ -2 & 1 & 0 \\ -2 & 0 & 1\end{bmatrix}`$

**b)** $`\begin{bmatrix}3 & 0 & -5 \\ \frac{1}{5} & -1 & 0 \\ 1 & 1 & -2\end{bmatrix}`$

**c)** $`\begin{bmatrix}-2 & 0 & 1 \\ -6 & -2 & 0 \\ 19 & 5 & -4\end{bmatrix}`$

**d)** $`\begin{bmatrix}-1 & 0 & 1 \\ -1 & 3 & 0 \\ -4 & 13 & -1\end{bmatrix}`$

**e)** $`\begin{bmatrix}5 & 0 & 1 \\ 1 & 1 & 0 \\ -7 & 1 & 0\end{bmatrix}`$

**f)** $`\begin{bmatrix}5 & 6 & 2 \\ 0 & -1 & -8 \\ 1 & 0 & -2\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

Son las raíces de la ecuación característica.

**a)** $`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda - 4 & 0 & -1 \\ 2 & \lambda - 1 & 0 \\ 2 & 0 & \lambda - 1\end{vmatrix}`$ = $`\left(\lambda - 3\right) \left(\lambda - 2\right) \left(\lambda - 1\right).`$

**Autovalores:** $`1`$ (simple), $`2`$ (simple), $`3`$ (simple).

**b)** $`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda - 3 & 0 & 5 \\ - \frac{1}{5} & \lambda + 1 & 0 \\ -1 & -1 & \lambda + 2\end{vmatrix}`$ = $`\lambda \left(\lambda^{2} - 2\right).`$

**Autovalores:** $`- \sqrt{2}`$ (simple), $`0`$ (simple), $`\sqrt{2}`$ (simple).

**c)** $`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda + 2 & 0 & -1 \\ 6 & \lambda + 2 & 0 \\ -19 & -5 & \lambda + 4\end{vmatrix}`$ = $`\left(\lambda + 8\right) \left(\lambda^{2} + 1\right).`$

**Autovalores:** $`-8`$ (simple), $`- i`$ (simple), $`i`$ (simple). Los que tienen $`i`$ son complejos, no reales.

**d)** $`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda + 1 & 0 & -1 \\ 1 & \lambda - 3 & 0 \\ 4 & -13 & \lambda + 1\end{vmatrix}`$ = $`\left(\lambda - 2\right) \left(\lambda^{2} + \lambda + 1\right).`$

**Autovalores:** $`2`$ (simple), $`- \frac{1}{2} - \frac{\sqrt{3} i}{2}`$ (simple), $`- \frac{1}{2} + \frac{\sqrt{3} i}{2}`$ (simple). Los que tienen $`i`$ son complejos, no reales.

**e)** $`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda - 5 & 0 & -1 \\ -1 & \lambda - 1 & 0 \\ 7 & -1 & \lambda\end{vmatrix}`$ = $`\left(\lambda - 2\right)^{3}.`$

**Autovalores:** $`2`$ (triple).

**f)** $`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda - 5 & -6 & -2 \\ 0 & \lambda + 1 & 8 \\ -1 & 0 & \lambda + 2\end{vmatrix}`$ = $`\left(\lambda - 3\right)^{2} \left(\lambda + 4\right).`$

**Autovalores:** $`-4`$ (simple), $`3`$ (doble).

</details>

---

### Ejercicio 6.6

Hallá bases de los autoespacios de las matrices del ejercicio 6.4.

**a)** $`\begin{bmatrix}4 & 0 & 1 \\ -2 & 1 & 0 \\ -2 & 0 & 1\end{bmatrix}`$

**b)** $`\begin{bmatrix}3 & 0 & -5 \\ \frac{1}{5} & -1 & 0 \\ 1 & 1 & -2\end{bmatrix}`$

**c)** $`\begin{bmatrix}-2 & 0 & 1 \\ -6 & -2 & 0 \\ 19 & 5 & -4\end{bmatrix}`$

**d)** $`\begin{bmatrix}-1 & 0 & 1 \\ -1 & 3 & 0 \\ -4 & 13 & -1\end{bmatrix}`$

**e)** $`\begin{bmatrix}5 & 0 & 1 \\ 1 & 1 & 0 \\ -7 & 1 & 0\end{bmatrix}`$

**f)** $`\begin{bmatrix}5 & 6 & 2 \\ 0 & -1 & -8 \\ 1 & 0 & -2\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

Para cada autovalor restamos $`\lambda`$ en la diagonal, reducimos y resolvemos.

**a)** $`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda - 4 & 0 & -1 \\ 2 & \lambda - 1 & 0 \\ 2 & 0 & \lambda - 1\end{vmatrix}`$ = $`\left(\lambda - 3\right) \left(\lambda - 2\right) \left(\lambda - 1\right).`$

**Autovalores:** $`1`$ (simple), $`2`$ (simple), $`3`$ (simple).

**Para** $`\lambda = 1`$: $`A - \lambda I = \begin{bmatrix}3 & 0 & 1 \\ -2 & 0 & 0 \\ -2 & 0 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(0,\ 1,\ 0)`$ (dimensión 1).

**Para** $`\lambda = 2`$: $`A - \lambda I`$ $`= \begin{bmatrix}2 & 0 & 1 \\ -2 & -1 & 0 \\ -2 & 0 & -1\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & \frac{1}{2} \\ 0 & 1 & -1 \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ -2,\ -2)`$ (dimensión 1).

**Para** $`\lambda = 3`$: $`A - \lambda I`$ $`= \begin{bmatrix}1 & 0 & 1 \\ -2 & -2 & 0 \\ -2 & 0 & -2\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 1 \\ 0 & 1 & -1 \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ -1,\ -1)`$ (dimensión 1).

**b)** $`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda - 3 & 0 & 5 \\ - \frac{1}{5} & \lambda + 1 & 0 \\ -1 & -1 & \lambda + 2\end{vmatrix}`$ = $`\lambda \left(\lambda^{2} - 2\right).`$

**Autovalores:** $`- \sqrt{2}`$ (simple), $`0`$ (simple), $`\sqrt{2}`$ (simple).

**Para** $`\lambda = - \sqrt{2}`$: Base del autoespacio: $`(15 - 5 \sqrt{2},\ - 2 \sqrt{2} - 1,\ 7)`$ (dimensión 1).

**Para** $`\lambda = 0`$: $`A - \lambda I`$ $`= \begin{bmatrix}3 & 0 & -5 \\ \frac{1}{5} & -1 & 0 \\ 1 & 1 & -2\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & - \frac{5}{3} \\ 0 & 1 & - \frac{1}{3} \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(5,\ 1,\ 3)`$ (dimensión 1).

**Para** $`\lambda = \sqrt{2}`$: Base del autoespacio: $`(5 \sqrt{2} + 15,\ -1 + 2 \sqrt{2},\ 7)`$ (dimensión 1).

**c)** $`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda + 2 & 0 & -1 \\ 6 & \lambda + 2 & 0 \\ -19 & -5 & \lambda + 4\end{vmatrix}`$ = $`\left(\lambda + 8\right) \left(\lambda^{2} + 1\right).`$

**Autovalores:** $`-8`$ (simple), $`- i`$ (simple), $`i`$ (simple). Los que tienen $`i`$ son complejos, no reales.

**Para** $`\lambda = -8`$: $`A - \lambda I = \begin{bmatrix}6 & 0 & 1 \\ -6 & 6 & 0 \\ 19 & 5 & 4\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & \frac{1}{6} \\ 0 & 1 & \frac{1}{6} \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ 1,\ -6)`$ (dimensión 1).

**Para** $`\lambda = - i`$: Base del autoespacio: $`(10 + 5 i,\ -18 - 24 i,\ 25)`$ (dimensión 1).

**Para** $`\lambda = i`$: Base del autoespacio: $`(10 - 5 i,\ -18 + 24 i,\ 25)`$ (dimensión 1).

**d)** $`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda + 1 & 0 & -1 \\ 1 & \lambda - 3 & 0 \\ 4 & -13 & \lambda + 1\end{vmatrix}`$ = $`\left(\lambda - 2\right) \left(\lambda^{2} + \lambda + 1\right).`$

**Autovalores:** $`2`$ (simple), $`- \frac{1}{2} - \frac{\sqrt{3} i}{2}`$ (simple), $`- \frac{1}{2} + \frac{\sqrt{3} i}{2}`$ (simple). Los que tienen $`i`$ son complejos, no reales.

**Para** $`\lambda = 2`$: $`A - \lambda I`$ $`= \begin{bmatrix}-3 & 0 & 1 \\ -1 & 1 & 0 \\ -4 & 13 & -3\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & - \frac{1}{3} \\ 0 & 1 & - \frac{1}{3} \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ 1,\ 3)`$ (dimensión 1).

**Para** $`\lambda = - \frac{1}{2} - \frac{\sqrt{3} i}{2}`$: Base del autoespacio: $`(13 + 13 \sqrt{3} i,\ 5 + 3 \sqrt{3} i,\ 26)`$ (dimensión 1).

**Para** $`\lambda = - \frac{1}{2} + \frac{\sqrt{3} i}{2}`$: Base del autoespacio: $`(13 - 13 \sqrt{3} i,\ 5 - 3 \sqrt{3} i,\ 26)`$ (dimensión 1).

**e)** $`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda - 5 & 0 & -1 \\ -1 & \lambda - 1 & 0 \\ 7 & -1 & \lambda\end{vmatrix}`$ = $`\left(\lambda - 2\right)^{3}.`$

**Autovalores:** $`2`$ (triple).

**Para** $`\lambda = 2`$: $`A - \lambda I`$ $`= \begin{bmatrix}3 & 0 & 1 \\ 1 & -1 & 0 \\ -7 & 1 & -2\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & \frac{1}{3} \\ 0 & 1 & \frac{1}{3} \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ 1,\ -3)`$ (dimensión 1).

**f)** $`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda - 5 & -6 & -2 \\ 0 & \lambda + 1 & 8 \\ -1 & 0 & \lambda + 2\end{vmatrix}`$ = $`\left(\lambda - 3\right)^{2} \left(\lambda + 4\right).`$

**Autovalores:** $`-4`$ (simple), $`3`$ (doble).

**Para** $`\lambda = -4`$: $`A - \lambda I = \begin{bmatrix}9 & 6 & 2 \\ 0 & 3 & -8 \\ 1 & 0 & 2\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 2 \\ 0 & 1 & - \frac{8}{3} \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(6,\ -8,\ -3)`$ (dimensión 1).

**Para** $`\lambda = 3`$: $`A - \lambda I`$ $`= \begin{bmatrix}2 & 6 & 2 \\ 0 & -4 & -8 \\ 1 & 0 & -5\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & -5 \\ 0 & 1 & 2 \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(5,\ -2,\ 1)`$ (dimensión 1).

</details>

---

### Ejercicio 6.7

Hallá la ecuación característica de cada matriz.

**a)** $`\begin{bmatrix}0 & 0 & 2 & 0 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & -2 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}`$

**b)** $`\begin{bmatrix}10 & -9 & 0 & 0 \\ 4 & -2 & 0 & 0 \\ 0 & 0 & -2 & -7 \\ 0 & 0 & 1 & 2\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**a)** $`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda & 0 & -2 & 0 \\ -1 & \lambda & -1 & 0 \\ 0 & -1 & \lambda + 2 & 0 \\ 0 & 0 & 0 & \lambda - 1\end{vmatrix}`$ = $`\left(\lambda - 1\right)^{2} \left(\lambda + 1\right) \left(\lambda + 2\right).`$

**Ecuación característica:** $`\lambda^{4} + \lambda^{3} - 3 \lambda^{2} - \lambda + 2 = 0.`$

**b)** $`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda - 10 & 9 & 0 & 0 \\ -4 & \lambda + 2 & 0 & 0 \\ 0 & 0 & \lambda + 2 & 7 \\ 0 & 0 & -1 & \lambda - 2\end{vmatrix}`$ = $`\left(\lambda - 4\right)^{2} \left(\lambda^{2} + 3\right).`$

**Ecuación característica:** $`\lambda^{4} - 8 \lambda^{3} + 19 \lambda^{2} - 24 \lambda + 48 = 0.`$

</details>

---

### Ejercicio 6.8

Hallá los autovalores de las matrices del ejercicio 6.7.

**a)** $`\begin{bmatrix}0 & 0 & 2 & 0 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & -2 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}`$

**b)** $`\begin{bmatrix}10 & -9 & 0 & 0 \\ 4 & -2 & 0 & 0 \\ 0 & 0 & -2 & -7 \\ 0 & 0 & 1 & 2\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

Son las raíces de la ecuación característica.

**a)** $`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda & 0 & -2 & 0 \\ -1 & \lambda & -1 & 0 \\ 0 & -1 & \lambda + 2 & 0 \\ 0 & 0 & 0 & \lambda - 1\end{vmatrix}`$ = $`\left(\lambda - 1\right)^{2} \left(\lambda + 1\right) \left(\lambda + 2\right).`$

**Autovalores:** $`-2`$ (simple), $`-1`$ (simple), $`1`$ (doble).

**b)** $`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda - 10 & 9 & 0 & 0 \\ -4 & \lambda + 2 & 0 & 0 \\ 0 & 0 & \lambda + 2 & 7 \\ 0 & 0 & -1 & \lambda - 2\end{vmatrix}`$ = $`\left(\lambda - 4\right)^{2} \left(\lambda^{2} + 3\right).`$

**Autovalores:** $`4`$ (doble), $`- \sqrt{3} i`$ (simple), $`\sqrt{3} i`$ (simple). Los que tienen $`i`$ son complejos, no reales.

</details>

---

### Ejercicio 6.9

Hallá bases de los autoespacios de las matrices del ejercicio 6.7.

**a)** $`\begin{bmatrix}0 & 0 & 2 & 0 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & -2 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}`$

**b)** $`\begin{bmatrix}10 & -9 & 0 & 0 \\ 4 & -2 & 0 & 0 \\ 0 & 0 & -2 & -7 \\ 0 & 0 & 1 & 2\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

Para cada autovalor restamos $`\lambda`$ en la diagonal, reducimos y resolvemos.

**a)** $`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda & 0 & -2 & 0 \\ -1 & \lambda & -1 & 0 \\ 0 & -1 & \lambda + 2 & 0 \\ 0 & 0 & 0 & \lambda - 1\end{vmatrix}`$ = $`\left(\lambda - 1\right)^{2} \left(\lambda + 1\right) \left(\lambda + 2\right).`$

**Autovalores:** $`-2`$ (simple), $`-1`$ (simple), $`1`$ (doble).

**Para** $`\lambda = -2`$: $`A - \lambda I`$ $`= \begin{bmatrix}2 & 0 & 2 & 0 \\ 1 & 2 & 1 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 3\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ 0,\ -1,\ 0)`$ (dimensión 1).

**Para** $`\lambda = -1`$: $`A - \lambda I`$ $`= \begin{bmatrix}1 & 0 & 2 & 0 \\ 1 & 1 & 1 & 0 \\ 0 & 1 & -1 & 0 \\ 0 & 0 & 0 & 2\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 2 & 0 \\ 0 & 1 & -1 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(2,\ -1,\ -1,\ 0)`$ (dimensión 1).

**Para** $`\lambda = 1`$: $`A - \lambda I`$ $`= \begin{bmatrix}-1 & 0 & 2 & 0 \\ 1 & -1 & 1 & 0 \\ 0 & 1 & -3 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & -2 & 0 \\ 0 & 1 & -3 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(2,\ 3,\ 1,\ 0),`$ $`(0,\ 0,\ 0,\ 1)`$ (dimensión 2).

**b)** $`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda - 10 & 9 & 0 & 0 \\ -4 & \lambda + 2 & 0 & 0 \\ 0 & 0 & \lambda + 2 & 7 \\ 0 & 0 & -1 & \lambda - 2\end{vmatrix}`$ = $`\left(\lambda - 4\right)^{2} \left(\lambda^{2} + 3\right).`$

**Autovalores:** $`4`$ (doble), $`- \sqrt{3} i`$ (simple), $`\sqrt{3} i`$ (simple). Los que tienen $`i`$ son complejos, no reales.

**Para** $`\lambda = 4`$: $`A - \lambda I`$ $`= \begin{bmatrix}6 & -9 & 0 & 0 \\ 4 & -6 & 0 & 0 \\ 0 & 0 & -6 & -7 \\ 0 & 0 & 1 & -2\end{bmatrix}`$ → $`\begin{bmatrix}1 & - \frac{3}{2} & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(3,\ 2,\ 0,\ 0)`$ (dimensión 1).

**Para** $`\lambda = - \sqrt{3} i`$: Base del autoespacio: $`(0,\ 0,\ -2 - \sqrt{3} i,\ 1)`$ (dimensión 1).

**Para** $`\lambda = \sqrt{3} i`$: Base del autoespacio: $`(0,\ 0,\ -2 + \sqrt{3} i,\ 1)`$ (dimensión 1).

</details>

---

### Ejercicio 6.10

Hallá los autovalores de estas matrices sin hacer cuentas.

**a)** $`\begin{bmatrix}-1 & 6 \\ 0 & 5\end{bmatrix}`$

**b)** $`\begin{bmatrix}3 & 0 & 0 \\ -2 & 7 & 0 \\ 4 & 8 & 1\end{bmatrix}`$

**c)** $`\begin{bmatrix}- \frac{1}{3} & 0 & 0 & 0 \\ 0 & - \frac{1}{3} & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & \frac{1}{2}\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

Son matrices triangulares o diagonales: el determinante de $`\lambda I-A`$ es el producto de la diagonal, así que **los autovalores son los números de la diagonal**.

**a)** $`-1`$ y $`5`$

**b)** $`3,`$ $`7`$ y $`1`$

**c)** $`-\frac{1}{3}`$ (doble), $`1`$ y $`\frac{1}{2}`$

</details>

---

### Ejercicio 6.11

Hallá los autovalores de $`A^9`$ para $`A`$ $`= \begin{bmatrix}1 & 3 & 7 & 11 \\ 0 & \frac{1}{2} & 3 & 8 \\ 0 & 0 & 0 & 4 \\ 0 & 0 & 0 & 2\end{bmatrix}.`$

<details>
<summary><b>Ver solución</b></summary>

$`A`$ es triangular, así que sus autovalores son $`1,`$ $`\frac{1}{2},`$ $`0`$ y $`2.`$

Si $`Av=\lambda v,`$ al aplicar $`A`$ otra vez queda $`A^2v=\lambda^2v,`$ y repitiendo, $`A^9v=\lambda^9v.`$ Entonces los autovalores de $`A^9`$ son las potencias novenas: **1, 1/512, 0 y 512**.

</details>

---

### Ejercicio 6.12

Para $`A = \begin{bmatrix}4 & 0 & 1 \\ 2 & 3 & 2 \\ 1 & 0 & 4\end{bmatrix}`$: **a)** hallá los autovalores; **b)** para cada uno, hallá el rango de $`\lambda I-A;`$ **c)** decidí si $`A`$ es diagonalizable.

<details>
<summary><b>Ver solución</b></summary>

$`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda - 4 & 0 & -1 \\ -2 & \lambda - 3 & -2 \\ -1 & 0 & \lambda - 4\end{vmatrix}`$ = $`\left(\lambda - 5\right) \left(\lambda - 3\right)^{2}.`$

**Autovalores:** $`3`$ (doble), $`5`$ (simple).

**Para** $`\lambda = 3`$: $`A - \lambda I = \begin{bmatrix}1 & 0 & 1 \\ 2 & 0 & 2 \\ 1 & 0 & 1\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 1 \\ 0 & 0 & 0 \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(0,\ 1,\ 0),`$ $`(1,\ 0,\ -1)`$ (dimensión 2).

**Para** $`\lambda = 5`$: $`A - \lambda I`$ $`= \begin{bmatrix}-1 & 0 & 1 \\ 2 & -2 & 2 \\ 1 & 0 & -1\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & -1 \\ 0 & 1 & -2 \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ 2,\ 1)`$ (dimensión 1).

Las dimensiones suman 3: **es diagonalizable**. Con $`P = \begin{bmatrix}0 & 1 & 1 \\ 1 & 0 & 2 \\ 0 & -1 & 1\end{bmatrix}`$ resulta $`P^{-1}AP = \begin{bmatrix}3 & 0 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 5\end{bmatrix}.`$

**Rangos:** $`\lambda I-A`$ tiene el mismo rango que $`A-\lambda I`$: 1 para $`\lambda=3`$ y 2 para $`\lambda=5.`$

</details>

---

### Ejercicio 6.13

Decidí si $`A = \begin{bmatrix}2 & 0 \\ 1 & 2\end{bmatrix}`$ es diagonalizable.

<details>
<summary><b>Ver solución</b></summary>

$`\det(\lambda I - A) = \begin{vmatrix}\lambda - 2 & 0 \\ -1 & \lambda - 2\end{vmatrix}`$ = $`\left(\lambda - 2\right)^{2}.`$

**Autovalores:** $`2`$ (doble).

**Para** $`\lambda = 2`$: $`A - \lambda I = \begin{bmatrix}0 & 0 \\ 1 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 \\ 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(0,\ 1)`$ (dimensión 1).

**No es diagonalizable:** $`\lambda = 2`$ tiene multiplicidad algebraica 2, pero su autoespacio tiene dimensión 1.

</details>

---

### Ejercicio 6.14

Decidí si $`A = \begin{bmatrix}2 & -3 \\ 1 & -1\end{bmatrix}`$ es diagonalizable.

<details>
<summary><b>Ver solución</b></summary>

$`\det(\lambda I - A) = \begin{vmatrix}\lambda - 2 & 3 \\ -1 & \lambda + 1\end{vmatrix}`$ = $`\lambda^{2} - \lambda + 1.`$

**Autovalores:** $`\frac{1}{2} - \frac{\sqrt{3} i}{2}`$ (simple), $`\frac{1}{2} + \frac{\sqrt{3} i}{2}`$ (simple). Los que tienen $`i`$ son complejos, no reales.

**Para** $`\lambda = \frac{1}{2} - \frac{\sqrt{3} i}{2}`$: Base del autoespacio: $`(3 - \sqrt{3} i,\ 2)`$ (dimensión 1).

**Para** $`\lambda = \frac{1}{2} + \frac{\sqrt{3} i}{2}`$: Base del autoespacio: $`(3 + \sqrt{3} i,\ 2)`$ (dimensión 1).

Como hay autovalores complejos, **no es diagonalizable en los reales** (en los complejos sí).

</details>

---

### Ejercicio 6.15

Decidí si $`A = \begin{bmatrix}3 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 1 & 2\end{bmatrix}`$ es diagonalizable.

<details>
<summary><b>Ver solución</b></summary>

$`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda - 3 & 0 & 0 \\ 0 & \lambda - 2 & 0 \\ 0 & -1 & \lambda - 2\end{vmatrix}`$ = $`\left(\lambda - 3\right) \left(\lambda - 2\right)^{2}.`$

**Autovalores:** $`2`$ (doble), $`3`$ (simple).

**Para** $`\lambda = 2`$: $`A - \lambda I = \begin{bmatrix}1 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 1 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(0,\ 0,\ 1)`$ (dimensión 1).

**Para** $`\lambda = 3`$: $`A - \lambda I = \begin{bmatrix}0 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 1 & -1\end{bmatrix}`$ → $`\begin{bmatrix}0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ 0,\ 0)`$ (dimensión 1).

**No es diagonalizable:** $`\lambda = 2`$ tiene multiplicidad algebraica 2, pero su autoespacio tiene dimensión 1.

</details>

---

### Ejercicio 6.16

Decidí si $`A = \begin{bmatrix}-1 & 0 & 1 \\ -1 & 3 & 0 \\ -4 & 13 & -1\end{bmatrix}`$ es diagonalizable.

<details>
<summary><b>Ver solución</b></summary>

$`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda + 1 & 0 & -1 \\ 1 & \lambda - 3 & 0 \\ 4 & -13 & \lambda + 1\end{vmatrix}`$ = $`\left(\lambda - 2\right) \left(\lambda^{2} + \lambda + 1\right).`$

**Autovalores:** $`2`$ (simple), $`- \frac{1}{2} - \frac{\sqrt{3} i}{2}`$ (simple), $`- \frac{1}{2} + \frac{\sqrt{3} i}{2}`$ (simple). Los que tienen $`i`$ son complejos, no reales.

**Para** $`\lambda = 2`$: $`A - \lambda I`$ $`= \begin{bmatrix}-3 & 0 & 1 \\ -1 & 1 & 0 \\ -4 & 13 & -3\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & - \frac{1}{3} \\ 0 & 1 & - \frac{1}{3} \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ 1,\ 3)`$ (dimensión 1).

**Para** $`\lambda = - \frac{1}{2} - \frac{\sqrt{3} i}{2}`$: Base del autoespacio: $`(13 + 13 \sqrt{3} i,\ 5 + 3 \sqrt{3} i,\ 26)`$ (dimensión 1).

**Para** $`\lambda = - \frac{1}{2} + \frac{\sqrt{3} i}{2}`$: Base del autoespacio: $`(13 - 13 \sqrt{3} i,\ 5 - 3 \sqrt{3} i,\ 26)`$ (dimensión 1).

Como hay autovalores complejos, **no es diagonalizable en los reales** (en los complejos sí).

</details>

---

### Ejercicio 6.17

Decidí si $`A`$ $`= \begin{bmatrix}2 & -1 & 0 & 1 \\ 0 & 2 & 1 & -1 \\ 0 & 0 & 3 & 2 \\ 0 & 0 & 0 & 3\end{bmatrix}`$ es diagonalizable.

<details>
<summary><b>Ver solución</b></summary>

$`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda - 2 & 1 & 0 & -1 \\ 0 & \lambda - 2 & -1 & 1 \\ 0 & 0 & \lambda - 3 & -2 \\ 0 & 0 & 0 & \lambda - 3\end{vmatrix}`$ = $`\left(\lambda - 3\right)^{2} \left(\lambda - 2\right)^{2}.`$

**Autovalores:** $`2`$ (doble), $`3`$ (doble).

**Para** $`\lambda = 2`$: $`A - \lambda I`$ $`= \begin{bmatrix}0 & -1 & 0 & 1 \\ 0 & 0 & 1 & -1 \\ 0 & 0 & 1 & 2 \\ 0 & 0 & 0 & 1\end{bmatrix}`$ → $`\begin{bmatrix}0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ 0,\ 0,\ 0)`$ (dimensión 1).

**Para** $`\lambda = 3`$: $`A - \lambda I`$ $`= \begin{bmatrix}-1 & -1 & 0 & 1 \\ 0 & -1 & 1 & -1 \\ 0 & 0 & 0 & 2 \\ 0 & 0 & 0 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 1 & 0 \\ 0 & 1 & -1 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ -1,\ -1,\ 0)`$ (dimensión 1).

**No es diagonalizable:** $`\lambda = 2`$ tiene multiplicidad algebraica 2, pero su autoespacio tiene dimensión 1; $`\lambda = 3`$ tiene multiplicidad algebraica 2, pero su autoespacio tiene dimensión 1.

</details>

---

### Ejercicio 6.18

Hallá una matriz $`P`$ que diagonalice a $`A = \begin{bmatrix}-14 & 12 \\ -20 & 17\end{bmatrix}`$ y calculá $`P^{-1}AP.`$

<details>
<summary><b>Ver solución</b></summary>

$`\det(\lambda I - A) = \begin{vmatrix}\lambda + 14 & -12 \\ 20 & \lambda - 17\end{vmatrix}`$ = $`\left(\lambda - 2\right) \left(\lambda - 1\right).`$

**Autovalores:** $`1`$ (simple), $`2`$ (simple).

**Para** $`\lambda = 1`$: $`A - \lambda I = \begin{bmatrix}-15 & 12 \\ -20 & 16\end{bmatrix}`$ → $`\begin{bmatrix}1 & - \frac{4}{5} \\ 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(4,\ 5)`$ (dimensión 1).

**Para** $`\lambda = 2`$: $`A - \lambda I = \begin{bmatrix}-16 & 12 \\ -20 & 15\end{bmatrix}`$ → $`\begin{bmatrix}1 & - \frac{3}{4} \\ 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(3,\ 4)`$ (dimensión 1).

Las dimensiones suman 2: **es diagonalizable**. Con $`P = \begin{bmatrix}4 & 3 \\ 5 & 4\end{bmatrix}`$ resulta $`P^{-1}AP = \begin{bmatrix}1 & 0 \\ 0 & 2\end{bmatrix}.`$

</details>

---

### Ejercicio 6.19

Hallá una matriz $`P`$ que diagonalice a $`A = \begin{bmatrix}1 & 0 \\ 6 & -1\end{bmatrix}`$ y calculá $`P^{-1}AP.`$

<details>
<summary><b>Ver solución</b></summary>

$`\det(\lambda I - A) = \begin{vmatrix}\lambda - 1 & 0 \\ -6 & \lambda + 1\end{vmatrix}`$ = $`\left(\lambda - 1\right) \left(\lambda + 1\right).`$

**Autovalores:** $`-1`$ (simple), $`1`$ (simple).

**Para** $`\lambda = -1`$: $`A - \lambda I = \begin{bmatrix}2 & 0 \\ 6 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 \\ 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(0,\ 1)`$ (dimensión 1).

**Para** $`\lambda = 1`$: $`A - \lambda I = \begin{bmatrix}0 & 0 \\ 6 & -2\end{bmatrix}`$ → $`\begin{bmatrix}1 & - \frac{1}{3} \\ 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ 3)`$ (dimensión 1).

Las dimensiones suman 2: **es diagonalizable**. Con $`P = \begin{bmatrix}0 & 1 \\ 1 & 3\end{bmatrix}`$ resulta $`P^{-1}AP = \begin{bmatrix}-1 & 0 \\ 0 & 1\end{bmatrix}.`$

</details>

---

### Ejercicio 6.20

Hallá una matriz $`P`$ que diagonalice a $`A = \begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 1 \\ 0 & 1 & 1\end{bmatrix}`$ y calculá $`P^{-1}AP.`$

<details>
<summary><b>Ver solución</b></summary>

$`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda - 1 & 0 & 0 \\ 0 & \lambda - 1 & -1 \\ 0 & -1 & \lambda - 1\end{vmatrix}`$ = $`\lambda \left(\lambda - 2\right) \left(\lambda - 1\right).`$

**Autovalores:** $`0`$ (simple), $`1`$ (simple), $`2`$ (simple).

**Para** $`\lambda = 0`$: $`A - \lambda I = \begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 1 \\ 0 & 1 & 1\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(0,\ 1,\ -1)`$ (dimensión 1).

**Para** $`\lambda = 1`$: $`A - \lambda I = \begin{bmatrix}0 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0\end{bmatrix}`$ → $`\begin{bmatrix}0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ 0,\ 0)`$ (dimensión 1).

**Para** $`\lambda = 2`$: $`A - \lambda I`$ $`= \begin{bmatrix}-1 & 0 & 0 \\ 0 & -1 & 1 \\ 0 & 1 & -1\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & -1 \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(0,\ 1,\ 1)`$ (dimensión 1).

Las dimensiones suman 3: **es diagonalizable**. Con $`P = \begin{bmatrix}0 & 1 & 0 \\ 1 & 0 & 1 \\ -1 & 0 & 1\end{bmatrix}`$ resulta $`P^{-1}AP = \begin{bmatrix}0 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 2\end{bmatrix}.`$

</details>

---

### Ejercicio 6.21

Hallá una matriz $`P`$ que diagonalice a $`A = \begin{bmatrix}2 & 0 & -2 \\ 0 & 3 & 0 \\ 0 & 0 & 3\end{bmatrix}`$ y calculá $`P^{-1}AP.`$

<details>
<summary><b>Ver solución</b></summary>

$`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda - 2 & 0 & 2 \\ 0 & \lambda - 3 & 0 \\ 0 & 0 & \lambda - 3\end{vmatrix}`$ = $`\left(\lambda - 3\right)^{2} \left(\lambda - 2\right).`$

**Autovalores:** $`2`$ (simple), $`3`$ (doble).

**Para** $`\lambda = 2`$: $`A - \lambda I = \begin{bmatrix}0 & 0 & -2 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}`$ → $`\begin{bmatrix}0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ 0,\ 0)`$ (dimensión 1).

**Para** $`\lambda = 3`$: $`A - \lambda I = \begin{bmatrix}-1 & 0 & -2 \\ 0 & 0 & 0 \\ 0 & 0 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 2 \\ 0 & 0 & 0 \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(0,\ 1,\ 0),`$ $`(2,\ 0,\ -1)`$ (dimensión 2).

Las dimensiones suman 3: **es diagonalizable**. Con $`P = \begin{bmatrix}1 & 0 & 2 \\ 0 & 1 & 0 \\ 0 & 0 & -1\end{bmatrix}`$ resulta $`P^{-1}AP = \begin{bmatrix}2 & 0 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 3\end{bmatrix}.`$

</details>

---

### Ejercicio 6.22

Hallá las multiplicidades algebraica y geométrica de cada autovalor de $`A`$ $`= \begin{bmatrix}19 & -9 & -6 \\ 25 & -11 & -9 \\ 17 & -9 & -4\end{bmatrix}`$ y decidí si es diagonalizable. Si lo es, hallá $`P`$ y $`P^{-1}AP.`$

<details>
<summary><b>Ver solución</b></summary>

$`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda - 19 & 9 & 6 \\ -25 & \lambda + 11 & 9 \\ -17 & 9 & \lambda + 4\end{vmatrix}`$ = $`\left(\lambda - 2\right) \left(\lambda - 1\right)^{2}.`$

**Autovalores:** $`1`$ (doble), $`2`$ (simple).

**Para** $`\lambda = 1`$: $`A - \lambda I`$ $`= \begin{bmatrix}18 & -9 & -6 \\ 25 & -12 & -9 \\ 17 & -9 & -5\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & -1 \\ 0 & 1 & - \frac{4}{3} \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(3,\ 4,\ 3)`$ (dimensión 1).

**Para** $`\lambda = 2`$: $`A - \lambda I`$ $`= \begin{bmatrix}17 & -9 & -6 \\ 25 & -13 & -9 \\ 17 & -9 & -6\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & - \frac{3}{4} \\ 0 & 1 & - \frac{3}{4} \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(3,\ 3,\ 4)`$ (dimensión 1).

**No es diagonalizable:** $`\lambda = 1`$ tiene multiplicidad algebraica 2, pero su autoespacio tiene dimensión 1.

La multiplicidad algebraica es la que figura al lado de cada autovalor, y la geométrica es la dimensión de su autoespacio.

</details>

---

### Ejercicio 6.23

Hallá las multiplicidades algebraica y geométrica de cada autovalor de $`A = \begin{bmatrix}-1 & 4 & -2 \\ -3 & 4 & 0 \\ -3 & 1 & 3\end{bmatrix}`$ y decidí si es diagonalizable. Si lo es, hallá $`P`$ y $`P^{-1}AP.`$

<details>
<summary><b>Ver solución</b></summary>

$`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda + 1 & -4 & 2 \\ 3 & \lambda - 4 & 0 \\ 3 & -1 & \lambda - 3\end{vmatrix}`$ = $`\left(\lambda - 3\right) \left(\lambda - 2\right) \left(\lambda - 1\right).`$

**Autovalores:** $`1`$ (simple), $`2`$ (simple), $`3`$ (simple).

**Para** $`\lambda = 1`$: $`A - \lambda I`$ $`= \begin{bmatrix}-2 & 4 & -2 \\ -3 & 3 & 0 \\ -3 & 1 & 2\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & -1 \\ 0 & 1 & -1 \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ 1,\ 1)`$ (dimensión 1).

**Para** $`\lambda = 2`$: $`A - \lambda I`$ $`= \begin{bmatrix}-3 & 4 & -2 \\ -3 & 2 & 0 \\ -3 & 1 & 1\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & - \frac{2}{3} \\ 0 & 1 & -1 \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(2,\ 3,\ 3)`$ (dimensión 1).

**Para** $`\lambda = 3`$: $`A - \lambda I`$ $`= \begin{bmatrix}-4 & 4 & -2 \\ -3 & 1 & 0 \\ -3 & 1 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & - \frac{1}{4} \\ 0 & 1 & - \frac{3}{4} \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ 3,\ 4)`$ (dimensión 1).

Las dimensiones suman 3: **es diagonalizable**. Con $`P = \begin{bmatrix}1 & 2 & 1 \\ 1 & 3 & 3 \\ 1 & 3 & 4\end{bmatrix}`$ resulta $`P^{-1}AP = \begin{bmatrix}1 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 3\end{bmatrix}.`$

La multiplicidad algebraica es la que figura al lado de cada autovalor, y la geométrica es la dimensión de su autoespacio.

</details>

---

### Ejercicio 6.24

Hallá las multiplicidades algebraica y geométrica de cada autovalor de $`A = \begin{bmatrix}5 & 0 & 0 \\ 1 & 5 & 0 \\ 0 & 1 & 5\end{bmatrix}`$ y decidí si es diagonalizable. Si lo es, hallá $`P`$ y $`P^{-1}AP.`$

<details>
<summary><b>Ver solución</b></summary>

$`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda - 5 & 0 & 0 \\ -1 & \lambda - 5 & 0 \\ 0 & -1 & \lambda - 5\end{vmatrix}`$ = $`\left(\lambda - 5\right)^{3}.`$

**Autovalores:** $`5`$ (triple).

**Para** $`\lambda = 5`$: $`A - \lambda I = \begin{bmatrix}0 & 0 & 0 \\ 1 & 0 & 0 \\ 0 & 1 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(0,\ 0,\ 1)`$ (dimensión 1).

**No es diagonalizable:** $`\lambda = 5`$ tiene multiplicidad algebraica 3, pero su autoespacio tiene dimensión 1.

La multiplicidad algebraica es la que figura al lado de cada autovalor, y la geométrica es la dimensión de su autoespacio.

</details>

---

### Ejercicio 6.25

Hallá las multiplicidades algebraica y geométrica de cada autovalor de $`A = \begin{bmatrix}0 & 0 & 0 \\ 0 & 0 & 0 \\ 3 & 0 & 1\end{bmatrix}`$ y decidí si es diagonalizable. Si lo es, hallá $`P`$ y $`P^{-1}AP.`$

<details>
<summary><b>Ver solución</b></summary>

$`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda & 0 & 0 \\ 0 & \lambda & 0 \\ -3 & 0 & \lambda - 1\end{vmatrix}`$ = $`\lambda^{2} \left(\lambda - 1\right).`$

**Autovalores:** $`0`$ (doble), $`1`$ (simple).

**Para** $`\lambda = 0`$: $`A - \lambda I = \begin{bmatrix}0 & 0 & 0 \\ 0 & 0 & 0 \\ 3 & 0 & 1\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & \frac{1}{3} \\ 0 & 0 & 0 \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(0,\ 1,\ 0),`$ $`(1,\ 0,\ -3)`$ (dimensión 2).

**Para** $`\lambda = 1`$: $`A - \lambda I = \begin{bmatrix}-1 & 0 & 0 \\ 0 & -1 & 0 \\ 3 & 0 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(0,\ 0,\ 1)`$ (dimensión 1).

Las dimensiones suman 3: **es diagonalizable**. Con $`P = \begin{bmatrix}0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & -3 & 1\end{bmatrix}`$ resulta $`P^{-1}AP = \begin{bmatrix}0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1\end{bmatrix}.`$

La multiplicidad algebraica es la que figura al lado de cada autovalor, y la geométrica es la dimensión de su autoespacio.

</details>

---

### Ejercicio 6.26

Hallá las multiplicidades algebraica y geométrica de cada autovalor de $`A`$ $`= \begin{bmatrix}-2 & 0 & 0 & 0 \\ 0 & -2 & 0 & 0 \\ 0 & 0 & 3 & 0 \\ 0 & 0 & 1 & 3\end{bmatrix}`$ y decidí si es diagonalizable. Si lo es, hallá $`P`$ y $`P^{-1}AP.`$

<details>
<summary><b>Ver solución</b></summary>

$`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda + 2 & 0 & 0 & 0 \\ 0 & \lambda + 2 & 0 & 0 \\ 0 & 0 & \lambda - 3 & 0 \\ 0 & 0 & -1 & \lambda - 3\end{vmatrix}`$ = $`\left(\lambda - 3\right)^{2} \left(\lambda + 2\right)^{2}.`$

**Autovalores:** $`-2`$ (doble), $`3`$ (doble).

**Para** $`\lambda = -2`$: $`A - \lambda I`$ $`= \begin{bmatrix}0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 5 & 0 \\ 0 & 0 & 1 & 5\end{bmatrix}`$ → $`\begin{bmatrix}0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ 0,\ 0,\ 0),`$ $`(0,\ 1,\ 0,\ 0)`$ (dimensión 2).

**Para** $`\lambda = 3`$: $`A - \lambda I`$ $`= \begin{bmatrix}-5 & 0 & 0 & 0 \\ 0 & -5 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(0,\ 0,\ 0,\ 1)`$ (dimensión 1).

**No es diagonalizable:** $`\lambda = 3`$ tiene multiplicidad algebraica 2, pero su autoespacio tiene dimensión 1.

La multiplicidad algebraica es la que figura al lado de cada autovalor, y la geométrica es la dimensión de su autoespacio.

</details>

---

### Ejercicio 6.27

Hallá las multiplicidades algebraica y geométrica de cada autovalor de $`A`$ $`= \begin{bmatrix}-2 & 0 & 0 & 0 \\ 0 & -2 & 5 & -5 \\ 0 & 0 & 3 & 0 \\ 0 & 0 & 0 & 3\end{bmatrix}`$ y decidí si es diagonalizable. Si lo es, hallá $`P`$ y $`P^{-1}AP.`$

<details>
<summary><b>Ver solución</b></summary>

$`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda + 2 & 0 & 0 & 0 \\ 0 & \lambda + 2 & -5 & 5 \\ 0 & 0 & \lambda - 3 & 0 \\ 0 & 0 & 0 & \lambda - 3\end{vmatrix}`$ = $`\left(\lambda - 3\right)^{2} \left(\lambda + 2\right)^{2}.`$

**Autovalores:** $`-2`$ (doble), $`3`$ (doble).

**Para** $`\lambda = -2`$: $`A - \lambda I`$ $`= \begin{bmatrix}0 & 0 & 0 & 0 \\ 0 & 0 & 5 & -5 \\ 0 & 0 & 5 & 0 \\ 0 & 0 & 0 & 5\end{bmatrix}`$ → $`\begin{bmatrix}0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ 0,\ 0,\ 0),`$ $`(0,\ 1,\ 0,\ 0)`$ (dimensión 2).

**Para** $`\lambda = 3`$: $`A - \lambda I`$ $`= \begin{bmatrix}-5 & 0 & 0 & 0 \\ 0 & -5 & 5 & -5 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 0 \\ 0 & 1 & -1 & 1 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(0,\ 1,\ 1,\ 0),`$ $`(0,\ 1,\ 0,\ -1)`$ (dimensión 2).

Las dimensiones suman 4: **es diagonalizable**. Con $`P`$ $`= \begin{bmatrix}1 & 0 & 0 & 0 \\ 0 & 1 & 1 & 1 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & -1\end{bmatrix}`$ resulta $`P^{-1}AP`$ $`= \begin{bmatrix}-2 & 0 & 0 & 0 \\ 0 & -2 & 0 & 0 \\ 0 & 0 & 3 & 0 \\ 0 & 0 & 0 & 3\end{bmatrix}.`$

La multiplicidad algebraica es la que figura al lado de cada autovalor, y la geométrica es la dimensión de su autoespacio.

</details>

---

## Problemas avanzados

### Ejercicio 6.28

Demostrá que, si $`\lambda`$ es autovalor de una matriz inversible $`A`$ con autovector $`x,`$ entonces $`\frac{1}{\lambda}`$ es autovalor de $`A^{-1}`$ con el mismo autovector.

<details>
<summary><b>Ver solución</b></summary>

Primero, $`\lambda\neq 0`$: si fuera cero, tendríamos $`Ax=0`$ con $`x\neq 0,`$ y eso no pasa en una matriz inversible.

Partimos de $`Ax=\lambda x`$ y multiplicamos por $`A^{-1}`$: $`x=\lambda A^{-1}x.`$ Dividimos por $`\lambda`$: $`A^{-1}x=\frac{1}{\lambda}x.`$ Eso es lo que había que probar.

</details>

---

### Ejercicio 6.29

Demostrá que, si $`\lambda`$ es autovalor de $`A`$ con autovector $`x`$ y $`s`$ es un número, entonces $`\lambda-s`$ es autovalor de $`A-sI`$ con el mismo autovector.

<details>
<summary><b>Ver solución</b></summary>

$`(A-sI)x`$ $`=Ax-sx`$ $`=\lambda x-sx`$ $`=(\lambda-s)x,`$ y $`x\neq 0.`$ Eso es lo que había que probar.

</details>

---

### Ejercicio 6.30

Hallá los autovalores y bases de los autoespacios de $`A = \begin{bmatrix}-2 & 2 & 3 \\ -2 & 3 & 2 \\ -4 & 2 & 5\end{bmatrix}.`$ Después usá los ejercicios 6.28 y 6.29 para hallar los de:

**a)** $`A^{-1}`$

**b)** $`A-3I`$

**c)** $`A+2I`$

<details>
<summary><b>Ver solución</b></summary>

$`\det(\lambda I - A)`$ $`= \begin{vmatrix}\lambda + 2 & -2 & -3 \\ 2 & \lambda - 3 & -2 \\ 4 & -2 & \lambda - 5\end{vmatrix}`$ = $`\left(\lambda - 3\right) \left(\lambda - 2\right) \left(\lambda - 1\right).`$

**Autovalores:** $`1`$ (simple), $`2`$ (simple), $`3`$ (simple).

**Para** $`\lambda = 1`$: $`A - \lambda I`$ $`= \begin{bmatrix}-3 & 2 & 3 \\ -2 & 2 & 2 \\ -4 & 2 & 4\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & -1 \\ 0 & 1 & 0 \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ 0,\ 1)`$ (dimensión 1).

**Para** $`\lambda = 2`$: $`A - \lambda I`$ $`= \begin{bmatrix}-4 & 2 & 3 \\ -2 & 1 & 2 \\ -4 & 2 & 3\end{bmatrix}`$ → $`\begin{bmatrix}1 & - \frac{1}{2} & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ 2,\ 0)`$ (dimensión 1).

**Para** $`\lambda = 3`$: $`A - \lambda I`$ $`= \begin{bmatrix}-5 & 2 & 3 \\ -2 & 0 & 2 \\ -4 & 2 & 2\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & -1 \\ 0 & 1 & -1 \\ 0 & 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ 1,\ 1)`$ (dimensión 1).

Los autovectores no cambian; solo cambian los autovalores.

**a)** Se invierten: $`1`$ con $`(1,\ 0,\ 1);`$ $`\frac{1}{2}`$ con $`(1,\ 2,\ 0);`$ $`\frac{1}{3}`$ con $`(1,\ 1,\ 1).`$

**b)** Se les resta 3: $`-2`$ con $`(1,\ 0,\ 1);`$ $`-1`$ con $`(1,\ 2,\ 0);`$ $`0`$ con $`(1,\ 1,\ 1).`$

**c)** Se les suma 2: $`3`$ con $`(1,\ 0,\ 1);`$ $`4`$ con $`(1,\ 2,\ 0);`$ $`5`$ con $`(1,\ 1,\ 1).`$

</details>
