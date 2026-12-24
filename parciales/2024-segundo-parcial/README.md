# Segundo parcial · 2024

[← Volver al índice](../../README.md) · [Descargar en PDF](2024-segundo-parcial.pdf)

Modelo tomado en la UNAHUR (Álgebra Lineal, primer cuatrimestre de 2024). No se incluye el examen original.

> Material de un estudiante, no oficial, elaborado con asistencia de IA. Las consignas están reformuladas. Puede tener errores.

---

### Ejercicio 1

Sea $`S`$ el conjunto de soluciones de $`x-2y+3z=0;`$ $`x+y+z=0.`$ Hallá una base de $`S`$ con componentes enteras y su dimensión, y decidí si $`S`$ es una recta, un plano o todo $`\mathbb{R}^3.`$

<details>
<summary><b>Ver solución</b></summary>

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & -2 & 3 & 0 \\ 1 & 1 & 1 & 0\end{bmatrix}`$

F₂ → F₂ − F₁:

$`\begin{bmatrix}1 & -2 & 3 & 0 \\ 0 & 3 & -2 & 0\end{bmatrix}`$

F₁ → 3F₁ + 2F₂:

$`\begin{bmatrix}3 & 0 & 5 & 0 \\ 0 & 3 & -2 & 0\end{bmatrix}`$

F₁ → F₁/3; F₂ → F₂/3:

$`\begin{bmatrix}1 & 0 & \frac{5}{3} & 0 \\ 0 & 1 & - \frac{2}{3} & 0\end{bmatrix}`$

**Sistema compatible indeterminado (SCI): tiene infinitas soluciones.**

$`x = - \frac{5 z}{3};`$ $`y = \frac{2 z}{3},`$ con $`z`$ libre.

Con $`z=3`$ salen números enteros: $`(-5,2,3).`$ **Base: {(−5, 2, 3)}. Dimensión 1: S es una recta** que pasa por el origen.

</details>

---

### Ejercicio 2

**a)** Diagonalizá $`A = \begin{bmatrix}1 & 2 \\ 2 & 4\end{bmatrix}.`$ **b)** Calculá $`A^{100}.`$

<details>
<summary><b>Ver solución</b></summary>

**a)** $`\det(\lambda I - A) = \begin{vmatrix}\lambda - 1 & -2 \\ -2 & \lambda - 4\end{vmatrix}`$ = $`\lambda \left(\lambda - 5\right).`$

**Autovalores:** $`0`$ (simple), $`5`$ (simple).

**Para** $`\lambda = 0`$: $`A - \lambda I = \begin{bmatrix}1 & 2 \\ 2 & 4\end{bmatrix}`$ → $`\begin{bmatrix}1 & 2 \\ 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(2,\ -1)`$ (dimensión 1).

**Para** $`\lambda = 5`$: $`A - \lambda I = \begin{bmatrix}-4 & 2 \\ 2 & -1\end{bmatrix}`$ → $`\begin{bmatrix}1 & - \frac{1}{2} \\ 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ 2)`$ (dimensión 1).

Con $`P = \begin{bmatrix}2 & 1 \\ -1 & 2\end{bmatrix}`$ y $`D = \begin{bmatrix}0 & 0 \\ 0 & 5\end{bmatrix}`$ vale $`A=PDP^{-1}.`$

**b)** $`A^{100}=PD^{100}P^{-1},`$ y solo hay que elevar la diagonal:

$`A^{100}`$ $`= \begin{bmatrix}2 & 1 \\ -1 & 2\end{bmatrix}\begin{bmatrix}0 & 0 \\ 0 & 5^{100}\end{bmatrix}\begin{bmatrix}\frac{2}{5} & - \frac{1}{5} \\ \frac{1}{5} & \frac{2}{5}\end{bmatrix}`$ $`= 5^{99}\begin{bmatrix}1 & 2 \\ 2 & 4\end{bmatrix}`$

</details>

---

### Ejercicio 3

Calculá el determinante y la matriz adjunta de $`A = \begin{bmatrix}1 & -2 & 3 \\ -3 & 1 & 2 \\ 3 & 2 & -1\end{bmatrix}.`$ Usalos para hallar $`A^{-1}.`$

<details>
<summary><b>Ver solución</b></summary>

**Determinante.** Desarrollamos por la primera fila, con signos alternados +, −, +. Los menores son:

$`M_{11} = \begin{vmatrix}1 & 2 \\ 2 & -1\end{vmatrix} = -5`$

$`M_{12} = \begin{vmatrix}-3 & 2 \\ 3 & -1\end{vmatrix} = -3`$

$`M_{13} = \begin{vmatrix}-3 & 1 \\ 3 & 2\end{vmatrix} = -9`$

Entonces el determinante es $`(-5) + 2 \cdot (-3) + 3 \cdot (-9) = -38.`$

**Adjunta.** Calculamos los nueve cofactores (el menor de cada lugar, con signos alternados) y trasponemos la matriz que forman:

$`\mathrm{Cof}(A)`$ $`= \begin{bmatrix}-5 & 3 & -9 \\ 4 & -10 & -8 \\ -7 & -11 & -5\end{bmatrix}`$

$`\mathrm{Adj}(A)`$ $`= \begin{bmatrix}-5 & 4 & -7 \\ 3 & -10 & -11 \\ -9 & -8 & -5\end{bmatrix}`$

**Inversa.** $`A^{-1}`$ $`= \frac{1}{\det A}\,\mathrm{Adj}(A)`$ $`= \begin{bmatrix}\frac{5}{38} & - \frac{2}{19} & \frac{7}{38} \\ - \frac{3}{38} & \frac{5}{19} & \frac{11}{38} \\ \frac{9}{38} & \frac{4}{19} & \frac{5}{38}\end{bmatrix}`$

</details>

---

### Ejercicio 4

$`T`$ es una transformación lineal de $`\mathbb{R}^3`$ en $`\mathbb{R}^2`$ con $`T(1,0,1)=(3,-3),`$ $`T(1,1,0)=(3,1)`$ y $`T(1,1,1)=(4,-2).`$ Calculá $`T(1,8,-2).`$

<details>
<summary><b>Ver solución</b></summary>

Escribimos $`(1,8,-2)`$ $`=c_1(1,0,1)+c_2(1,1,0)`$ $`{}+c_3(1,1,1).`$ Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 1 & 1 & 1 \\ 0 & 1 & 1 & 8 \\ 1 & 0 & 1 & -2\end{bmatrix}`$

F₃ → F₃ − F₁:

$`\begin{bmatrix}1 & 1 & 1 & 1 \\ 0 & 1 & 1 & 8 \\ 0 & -1 & 0 & -3\end{bmatrix}`$

F₃ → F₃ + F₂:

$`\begin{bmatrix}1 & 1 & 1 & 1 \\ 0 & 1 & 1 & 8 \\ 0 & 0 & 1 & 5\end{bmatrix}`$

F₁ → F₁ − F₃; F₂ → F₂ − F₃:

$`\begin{bmatrix}1 & 1 & 0 & -4 \\ 0 & 1 & 0 & 3 \\ 0 & 0 & 1 & 5\end{bmatrix}`$

F₁ → F₁ − F₂:

$`\begin{bmatrix}1 & 0 & 0 & -7 \\ 0 & 1 & 0 & 3 \\ 0 & 0 & 1 & 5\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`c_{1} = -7,\quad c_{2} = 3,\quad c_{3} = 5`$

**Verificación.** $`\left(-7\right) + 3 + 5 = 1;`$ $`3 + 5 = 8;`$ $`\left(-7\right) + 5 = -2.`$

Como $`T`$ es lineal, se aplica con los mismos coeficientes:

$`T(1,8,-2)`$ $`=-7(3,-3) +3(3,1) +5(4,-2)`$

**T(1, 8, −2) = (8, 14).**

</details>
