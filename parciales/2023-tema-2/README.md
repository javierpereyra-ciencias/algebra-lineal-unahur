# Matemática II · Primer parcial · 2023 · Tema 2

[← Volver al índice](../../README.md) · [Descargar en PDF](2023-tema-2.pdf)

Modelo tomado en la UNAHUR (Matemática II, 2023. Incluye congruencias e inducción, que no son temas de Álgebra Lineal). No se incluye el examen original.

> Material de un estudiante, no oficial, elaborado con asistencia de IA. Las consignas están reformuladas. Puede tener errores.

---

### Ejercicio 1

**a)** Hallá por Gauss–Jordan la inversa de $`A = \begin{bmatrix}2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2\end{bmatrix}.`$ **b)** Calculá su determinante.

<details>
<summary><b>Ver solución</b></summary>

**a)** Ponemos la identidad a la derecha y reducimos por filas hasta que aparezca a la izquierda:

$`\begin{bmatrix}2 & -1 & 0 & 1 & 0 & 0 \\ -1 & 2 & -1 & 0 & 1 & 0 \\ 0 & -1 & 2 & 0 & 0 & 1\end{bmatrix}`$

F₁ ↔ F₂; F₁ → −F₁; F₂ → F₂ − 2F₁:

$`\begin{bmatrix}1 & -2 & 1 & 0 & -1 & 0 \\ 0 & 3 & -2 & 1 & 2 & 0 \\ 0 & -1 & 2 & 0 & 0 & 1\end{bmatrix}`$

F₂ ↔ F₃; F₂ → −F₂; F₃ → F₃ − 3F₂:

$`\begin{bmatrix}1 & -2 & 1 & 0 & -1 & 0 \\ 0 & 1 & -2 & 0 & 0 & -1 \\ 0 & 0 & 4 & 1 & 2 & 3\end{bmatrix}`$

F₁ → 4F₁ − F₃; F₂ → 2F₂ + F₃:

$`\begin{bmatrix}4 & -8 & 0 & -1 & -6 & -3 \\ 0 & 2 & 0 & 1 & 2 & 1 \\ 0 & 0 & 4 & 1 & 2 & 3\end{bmatrix}`$

F₁ → F₁ + 4F₂:

$`\begin{bmatrix}4 & 0 & 0 & 3 & 2 & 1 \\ 0 & 2 & 0 & 1 & 2 & 1 \\ 0 & 0 & 4 & 1 & 2 & 3\end{bmatrix}`$

F₁ → F₁/4; F₂ → F₂/2; F₃ → F₃/4:

$`\begin{bmatrix}1 & 0 & 0 & \frac{3}{4} & \frac{1}{2} & \frac{1}{4} \\ 0 & 1 & 0 & \frac{1}{2} & 1 & \frac{1}{2} \\ 0 & 0 & 1 & \frac{1}{4} & \frac{1}{2} & \frac{3}{4}\end{bmatrix}`$

**Inversa:** $`\begin{bmatrix}\frac{3}{4} & \frac{1}{2} & \frac{1}{4} \\ \frac{1}{2} & 1 & \frac{1}{2} \\ \frac{1}{4} & \frac{1}{2} & \frac{3}{4}\end{bmatrix}`$

**b)** Desarrollamos por la primera fila, con signos alternados +, −, +. Los menores son:

$`M_{11} = \begin{vmatrix}2 & -1 \\ -1 & 2\end{vmatrix} = 3`$

$`M_{12} = \begin{vmatrix}-1 & -1 \\ 0 & 2\end{vmatrix} = -2`$

Entonces el determinante es $`2 \cdot 3 + (-2) = 4.`$

</details>

---

### Ejercicio 2

Para el sistema $`x-2y+4z=\alpha;`$ $`2x+3y-z=\beta;`$ $`3x+y+3z=\gamma`$: **a)** decidí para qué ternas $`(\alpha,\beta,\gamma)`$ es incompatible, compatible indeterminado o compatible determinado; **b)** elegí una terna de cada caso posible, resolvelo y decí si el conjunto solución es un punto, una recta o un plano.

<details>
<summary><b>Ver solución</b></summary>

**a)** El lado izquierdo de la tercera ecuación es la suma de los otros dos. Con F₃ → F₃ − F₁ − F₂ queda $`0=\gamma-\alpha-\beta.`$

- Si $`\gamma\neq\alpha+\beta`$: **incompatible**.
- Si $`\gamma=\alpha+\beta`$: quedan dos ecuaciones independientes para tres incógnitas, **compatible indeterminado**.
- **Nunca** es compatible determinado.

**b)** Elegimos $`(1,2,3),`$ que cumple $`3=1+2.`$ Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & -2 & 4 & 1 \\ 2 & 3 & -1 & 2 \\ 3 & 1 & 3 & 3\end{bmatrix}`$

F₂ → F₂ − 2F₁; F₃ → F₃ − 3F₁:

$`\begin{bmatrix}1 & -2 & 4 & 1 \\ 0 & 7 & -9 & 0 \\ 0 & 7 & -9 & 0\end{bmatrix}`$

F₃ → F₃ − F₂:

$`\begin{bmatrix}1 & -2 & 4 & 1 \\ 0 & 7 & -9 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → 7F₁ + 2F₂:

$`\begin{bmatrix}7 & 0 & 10 & 7 \\ 0 & 7 & -9 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁/7; F₂ → F₂/7:

$`\begin{bmatrix}1 & 0 & \frac{10}{7} & 1 \\ 0 & 1 & - \frac{9}{7} & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

**Sistema compatible indeterminado (SCI): tiene infinitas soluciones.**

$`x = 1 - \frac{10 z}{7};`$ $`y = \frac{9 z}{7},`$ con $`z`$ libre.

Hay una sola variable libre: **el conjunto solución es una recta**.

</details>

---

### Ejercicio 3

Sea $`A`$ una matriz de $`3\times 3`$ en la que la fila 1 menos la fila 2 da la fila 3. **a)** Demostrá que $`Ax = \begin{bmatrix}3 \\ 2 \\ -1\end{bmatrix}`$ no tiene solución. **b)** ¿Es inversible $`A`$?

<details>
<summary><b>Ver solución</b></summary>

**a)** Si a la primera ecuación le restamos la segunda, el lado izquierdo es igual al de la tercera. Entonces tendría que ser $`3-2=-1.`$ Es falso, así que **no hay solución**.

**b)** **No es inversible:** una fila es combinación de las otras, y entonces el determinante es 0.

</details>

---

### Ejercicio 4

Resolvé $`6x\equiv 3`$ (mód 21) y expresá las soluciones módulo 21.

<details>
<summary><b>Ver solución</b></summary>

El máximo común divisor de 6 y 21 es 3, y 3 divide a 3: hay 3 soluciones módulo 21.

Dividimos todo por 3: $`2x\equiv 1`$ (mód 7). Multiplicamos por 4, porque $`2\cdot 4=8\equiv 1`$ (mód 7): $`x\equiv 4`$ (mód 7).

**Soluciones: 4, 11 y 18** (mód 21).

</details>

---

### Ejercicio 5

Probá por inducción que $`\sum_{k=0}^{n}(3+5k)=\frac{(n+1)(6+5n)}{2}`$ para todo $`n`$ natural.

<details>
<summary><b>Ver solución</b></summary>

**Base.** Con $`n=0`$: a la izquierda queda $`3`$ y a la derecha $`\frac{1\cdot 6}{2}=3.`$

**Paso inductivo.** Suponemos que vale para $`n.`$ Para $`n+1`$ se suma un término más, $`3+5(n+1)=8+5n`$:

$`\frac{(n+1)(6+5n)}{2}+8+5n`$ $`=\frac{5n^2+21n+22}{2}`$ $`=\frac{(n+2)(5n+11)}{2}`$

Eso es la fórmula con $`n+1`$ en lugar de $`n,`$ porque $`6+5(n+1)=5n+11.`$ **Vale para todo n.**

</details>
