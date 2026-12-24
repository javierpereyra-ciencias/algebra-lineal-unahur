# Matemática II · Primer parcial · 2023 · Tema 1

[← Volver al índice](../../README.md) · [Descargar en PDF](2023-tema-1.pdf)

Modelo tomado en la UNAHUR (Matemática II, 2023. Incluye congruencias e inducción, que no son temas de Álgebra Lineal). No se incluye el examen original.

> Material de un estudiante, no oficial, elaborado con asistencia de IA. Las consignas están reformuladas. Puede tener errores.

---

### Ejercicio 1

**a)** Hallá por Gauss–Jordan la inversa de $`A = \begin{bmatrix}0 & 0 & 1 \\ 0 & 1 & 1 \\ 1 & 1 & 1\end{bmatrix}.`$ **b)** Calculá su determinante desarrollando por la primera columna.

<details>
<summary><b>Ver solución</b></summary>

**a)** Ponemos la identidad a la derecha y reducimos por filas hasta que aparezca a la izquierda:

$`\begin{bmatrix}0 & 0 & 1 & 1 & 0 & 0 \\ 0 & 1 & 1 & 0 & 1 & 0 \\ 1 & 1 & 1 & 0 & 0 & 1\end{bmatrix}`$

F₁ ↔ F₃:

$`\begin{bmatrix}1 & 1 & 1 & 0 & 0 & 1 \\ 0 & 1 & 1 & 0 & 1 & 0 \\ 0 & 0 & 1 & 1 & 0 & 0\end{bmatrix}`$

F₁ → F₁ − F₃; F₂ → F₂ − F₃:

$`\begin{bmatrix}1 & 1 & 0 & -1 & 0 & 1 \\ 0 & 1 & 0 & -1 & 1 & 0 \\ 0 & 0 & 1 & 1 & 0 & 0\end{bmatrix}`$

F₁ → F₁ − F₂:

$`\begin{bmatrix}1 & 0 & 0 & 0 & -1 & 1 \\ 0 & 1 & 0 & -1 & 1 & 0 \\ 0 & 0 & 1 & 1 & 0 & 0\end{bmatrix}`$

**Inversa:** $`\begin{bmatrix}0 & -1 & 1 \\ -1 & 1 & 0 \\ 1 & 0 & 0\end{bmatrix}`$

**b)** En la primera columna solo hay un 1, en la fila 3, que lleva signo +: $`\det A = 1 \cdot \begin{vmatrix}0 & 1 \\ 1 & 1\end{vmatrix} = -1.`$

</details>

---

### Ejercicio 2

Para el sistema $`2x+2y+\alpha z=1;`$ $`2x+\alpha y+8z=3`$: **a)** decidí para qué valores de $`\alpha`$ es incompatible, compatible indeterminado o compatible determinado; **b)** elegí un valor de cada caso posible, resolvelo y decí si el conjunto solución es un punto, una recta o un plano.

<details>
<summary><b>Ver solución</b></summary>

**a)** Con F₂ → F₂ − F₁ la segunda ecuación queda $`(\alpha-2)y+(8-\alpha)z=2.`$

Los dos coeficientes no pueden ser cero a la vez, porque $`\alpha`$ no puede valer 2 y 8 al mismo tiempo. Entonces siempre hay dos pivotes, y como hay tres incógnitas queda una libre.

**El sistema es compatible indeterminado para todo α real.** Nunca es incompatible ni determinado.

**b)** Elegimos α = 2. Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}2 & 2 & 2 & 1 \\ 2 & 2 & 8 & 3\end{bmatrix}`$

F₂ → F₂ − F₁:

$`\begin{bmatrix}2 & 2 & 2 & 1 \\ 0 & 0 & 6 & 2\end{bmatrix}`$

F₂ → F₂/2:

$`\begin{bmatrix}2 & 2 & 2 & 1 \\ 0 & 0 & 3 & 1\end{bmatrix}`$

F₁ → 3F₁ − 2F₂:

$`\begin{bmatrix}6 & 6 & 0 & 1 \\ 0 & 0 & 3 & 1\end{bmatrix}`$

F₁ → F₁/6; F₂ → F₂/3:

$`\begin{bmatrix}1 & 1 & 0 & \frac{1}{6} \\ 0 & 0 & 1 & \frac{1}{3}\end{bmatrix}`$

**Sistema compatible indeterminado (SCI): tiene infinitas soluciones.**

$`x = \frac{1}{6} - y;`$ $`z = \frac{1}{3},`$ con $`y`$ libre.

Hay una sola variable libre: **el conjunto solución es una recta**.

</details>

---

### Ejercicio 3

Sea $`A`$ una matriz de $`3\times 3`$ en la que la fila 1 más la fila 2 da la fila 3. **a)** Demostrá que $`Ax = \begin{bmatrix}1 \\ 2 \\ 4\end{bmatrix}`$ no tiene solución. **b)** ¿Es inversible $`A`$?

<details>
<summary><b>Ver solución</b></summary>

**a)** Si sumamos las dos primeras ecuaciones, el lado izquierdo es igual al de la tercera. Entonces los términos independientes también tendrían que sumar: $`1+2=4.`$ Es falso, así que **no hay solución**.

**b)** **No es inversible.** Si lo fuera, el sistema tendría solución para cualquier $`b.`$ También se ve porque una fila es combinación de las otras y el determinante es 0.

</details>

---

### Ejercicio 4

Resolvé $`18x\equiv 30`$ (mód 42) y expresá las soluciones módulo 42.

<details>
<summary><b>Ver solución</b></summary>

El máximo común divisor de 18 y 42 es 6, y 6 divide a 30: hay 6 soluciones módulo 42.

Dividimos todo por 6: $`3x\equiv 5`$ (mód 7). Multiplicamos por 5, porque $`3\cdot 5=15\equiv 1`$ (mód 7): $`x\equiv 25\equiv 4`$ (mód 7).

Sumando 7 desde el 4 salen todas: **4, 11, 18, 25, 32 y 39** (mód 42).

</details>

---

### Ejercicio 5

Probá por inducción que $`3^{2n+2}+2^{6n+1}`$ es divisible por 11 para todo $`n`$ natural.

<details>
<summary><b>Ver solución</b></summary>

Llamamos $`S_n=3^{2n+2}+2^{6n+1}.`$

**Base.** $`S_0=9+2=11.`$ Si los naturales empiezan en 1: $`S_1=81+128=209=11\cdot 19.`$

**Paso inductivo.** Suponemos que $`S_n`$ es múltiplo de 11. Entonces:

$`S_{n+1}`$ $`=9\cdot 3^{2n+2}+64\cdot 2^{6n+1}`$ $`=9S_n+55\cdot 2^{6n+1}`$

Los dos términos son múltiplos de 11: el primero por hipótesis y el segundo porque $`55=5\cdot 11.`$ **Vale para todo n.**

</details>
