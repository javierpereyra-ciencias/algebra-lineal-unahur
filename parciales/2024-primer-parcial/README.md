# Primer parcial · 2024

[← Volver al índice](../../README.md) · [Descargar en PDF](2024-primer-parcial.pdf)

Modelo tomado en la UNAHUR (Álgebra Lineal, primer cuatrimestre de 2024). No se incluye el examen original.

> Material de un estudiante, no oficial, elaborado con asistencia de IA. Las consignas están reformuladas. Puede tener errores.

---

### Ejercicio 1

**a)** Hallá por Gauss–Jordan la inversa de $`A = \begin{bmatrix}1 & 1 & 1 \\ 1 & 3 & 3 \\ 1 & 3 & 4\end{bmatrix}.`$ **b)** Usala para resolver $`Ax = \begin{bmatrix}1 \\ 1 \\ 1\end{bmatrix}.`$

<details>
<summary><b>Ver solución</b></summary>

**a)** Ponemos la identidad a la derecha y reducimos por filas hasta que aparezca a la izquierda:

$`\begin{bmatrix}1 & 1 & 1 & 1 & 0 & 0 \\ 1 & 3 & 3 & 0 & 1 & 0 \\ 1 & 3 & 4 & 0 & 0 & 1\end{bmatrix}`$

F₂ → F₂ − F₁; F₃ → F₃ − F₁:

$`\begin{bmatrix}1 & 1 & 1 & 1 & 0 & 0 \\ 0 & 2 & 2 & -1 & 1 & 0 \\ 0 & 2 & 3 & -1 & 0 & 1\end{bmatrix}`$

F₃ → F₃ − F₂:

$`\begin{bmatrix}1 & 1 & 1 & 1 & 0 & 0 \\ 0 & 2 & 2 & -1 & 1 & 0 \\ 0 & 0 & 1 & 0 & -1 & 1\end{bmatrix}`$

F₁ → F₁ − F₃; F₂ → F₂ − 2F₃:

$`\begin{bmatrix}1 & 1 & 0 & 1 & 1 & -1 \\ 0 & 2 & 0 & -1 & 3 & -2 \\ 0 & 0 & 1 & 0 & -1 & 1\end{bmatrix}`$

F₁ → 2F₁ − F₂:

$`\begin{bmatrix}2 & 0 & 0 & 3 & -1 & 0 \\ 0 & 2 & 0 & -1 & 3 & -2 \\ 0 & 0 & 1 & 0 & -1 & 1\end{bmatrix}`$

F₁ → F₁/2; F₂ → F₂/2:

$`\begin{bmatrix}1 & 0 & 0 & \frac{3}{2} & - \frac{1}{2} & 0 \\ 0 & 1 & 0 & - \frac{1}{2} & \frac{3}{2} & -1 \\ 0 & 0 & 1 & 0 & -1 & 1\end{bmatrix}`$

**Inversa:** $`\begin{bmatrix}\frac{3}{2} & - \frac{1}{2} & 0 \\ - \frac{1}{2} & \frac{3}{2} & -1 \\ 0 & -1 & 1\end{bmatrix}`$

**b)** Multiplicamos: $`x = A^{-1}b = \begin{bmatrix}1 \\ 0 \\ 0\end{bmatrix}.`$ Se ve directamente que cumple: $`b`$ es la primera columna de $`A.`$

</details>

---

### Ejercicio 2

Hallá las matrices elementales $`E_{21},`$ $`E_{31}`$ y $`E_{32}`$ que llevan a $`A = \begin{bmatrix}2 & 1 & 0 \\ 3 & \frac{5}{2} & 1 \\ -2 & 3 & 0\end{bmatrix}`$ a una forma triangular $`U=E_{32}E_{31}E_{21}A.`$ Calculá también la matriz $`M`$ tal que $`MA=U.`$

<details>
<summary><b>Ver solución</b></summary>

Cada matriz elemental es la identidad con una sola operación por filas hecha encima.

- Para anular el 3: F₂ → F₂ − (3/2)F₁. $`E_{21} = \begin{bmatrix}1 & 0 & 0 \\ - \frac{3}{2} & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}`$
- Para anular el −2: F₃ → F₃ + F₁. $`E_{31} = \begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 1 & 0 & 1\end{bmatrix}`$

Hasta acá queda $`\begin{bmatrix}2 & 1 & 0 \\ 0 & 1 & 1 \\ 0 & 4 & 0\end{bmatrix}.`$

- Para anular el 4: F₃ → F₃ − 4F₂. $`E_{32} = \begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & -4 & 1\end{bmatrix}`$

Multiplicamos en ese orden, con la primera operación a la derecha:

$`M`$ $`= E_{32}E_{31}E_{21}`$ $`= \begin{bmatrix}1 & 0 & 0 \\ - \frac{3}{2} & 1 & 0 \\ 7 & -4 & 1\end{bmatrix}`$

$`U = MA = \begin{bmatrix}2 & 1 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & -4\end{bmatrix}`$

</details>

---

### Ejercicio 3

¿Cuáles de estos conjuntos son subespacios de $`\mathbb{R}^3`$? Demostralo o mostrá un contraejemplo.

**a)** Los vectores $`(b_1,b_2,b_3)`$ que cumplen $`2b_1-b_2+3b_3=0.`$

**b)** Los vectores $`(b_1,b_2,b_3)`$ que cumplen $`b_1b_2=0.`$

<details>
<summary><b>Ver solución</b></summary>

**a) Sí es subespacio.** Contiene al cero, porque $`0-0+0=0.`$ Si $`u`$ y $`v`$ cumplen la ecuación, sumando las dos igualdades se ve que $`u+v`$ también la cumple. Y si $`u`$ la cumple, al multiplicar todo por $`c`$ se ve que $`cu`$ también.

**b) No es subespacio.** $`(1,0,0)`$ y $`(0,1,0)`$ están en el conjunto, pero su suma $`(1,1,0)`$ no, porque $`1\cdot 1\neq 0.`$

</details>

---

### Ejercicio 4

Para el sistema $`Ax=b`$ con $`A`$ $`= \begin{bmatrix}1 & -1 & 2 & 4 & 6 \\ 1 & -1 & 3 & 7 & 11 \\ 0 & 0 & 1 & 3 & 5\end{bmatrix}`$ y $`b = \begin{bmatrix}1 \\ 2 \\ 1\end{bmatrix}`$:

**a)** reducí la matriz ampliada; **b)** indicá las variables pivote y las libres, y escribí la solución general como una solución particular más las soluciones especiales de $`Ax=0.`$

<details>
<summary><b>Ver solución</b></summary>

**a)** Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & -1 & 2 & 4 & 6 & 1 \\ 1 & -1 & 3 & 7 & 11 & 2 \\ 0 & 0 & 1 & 3 & 5 & 1\end{bmatrix}`$

F₂ → F₂ − F₁:

$`\begin{bmatrix}1 & -1 & 2 & 4 & 6 & 1 \\ 0 & 0 & 1 & 3 & 5 & 1 \\ 0 & 0 & 1 & 3 & 5 & 1\end{bmatrix}`$

F₃ → F₃ − F₂:

$`\begin{bmatrix}1 & -1 & 2 & 4 & 6 & 1 \\ 0 & 0 & 1 & 3 & 5 & 1 \\ 0 & 0 & 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁ − 2F₂:

$`\begin{bmatrix}1 & -1 & 0 & -2 & -4 & -1 \\ 0 & 0 & 1 & 3 & 5 & 1 \\ 0 & 0 & 0 & 0 & 0 & 0\end{bmatrix}`$

**Sistema compatible indeterminado (SCI): tiene infinitas soluciones.**

$`x_{1} = x_{2} + 2 x_{4} + 4 x_{5} - 1;`$ $`x_{3} = - 3 x_{4} - 5 x_{5} + 1,`$ con $`x_{2},`$ $`x_{4}`$ y $`x_{5}`$ libres.

**b)** Las variables pivote son $`x_1`$ y $`x_3;`$ las libres son $`x_2,`$ $`x_4`$ y $`x_5.`$

- **Solución particular**, con las tres libres en cero: $`(-1,0,1,0,0).`$
- **Soluciones especiales** de $`Ax=0,`$ con una libre en 1 y las otras en 0:
  - con $`x_2=1`$: $`(1,1,0,0,0)`$
  - con $`x_4=1`$: $`(2,0,-3,1,0)`$
  - con $`x_5=1`$: $`(4,0,-5,0,1)`$

**Solución general:**

$`x=(-1,0,1,0,0)+r(1,1,0,0,0)`$

$`\quad+\,s(2,0,-3,1,0)+t(4,0,-5,0,1)`$

</details>
