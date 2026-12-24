# Final integrador · Primer cuatrimestre de 2026

[← Volver al índice](../../README.md) · [Descargar en PDF](2026-1c.pdf)

Modelo tomado en la UNAHUR (Álgebra Lineal, primer cuatrimestre de 2026). No se incluye el examen original.

> Material de un estudiante, no oficial, elaborado con asistencia de IA. Las consignas están reformuladas. Puede tener errores.

---

### Ejercicio 1

El plano $`\pi`$ pasa por $`(1,1,1),`$ $`(3,-2,1)`$ y $`(-1,-6,-3).`$ La recta $`L`$ es $`X=(3,-2,1)+t(-6,4,-2).`$ **a)** ¿Son subespacios de $`\mathbb{R}^3`$? **b)** Hallá la intersección.

<details>
<summary><b>Ver solución</b></summary>

**Ecuación del plano.** Dos vectores del plano son $`(2,\ -3,\ 0)`$ y $`(-2,\ -7,\ -4).`$ Su producto vectorial es $`(12,\ 8,\ -20).`$ Ecuación: $`3 x + 2 y - 5 z = 0.`$ Vectorial: $`(x,y,z)`$ $`= (1,\ 1,\ 1) + s\,(2,\ -3,\ 0) + t\,(5,\ 0,\ 3).`$

**a)** Una recta o un plano son subespacios cuando pasan por el origen.

- El plano: al reemplazar $`(0,0,0)`$ la ecuación se cumple. **Es subespacio.** 
- La recta: con $`t=\frac{1}{2}`$ da $`(3-3,\ -2+2,\ 1-1)=(0,0,0).`$ **Es subespacio.**

**b)** Al reemplazar la recta en el plano, el parámetro se cancela y queda $`0 = 0,`$ que siempre se cumple: **la recta está contenida en el plano**.

</details>

---

### Ejercicio 2

**a)** Mostrá que $`v_1=(1,2,3,4),`$ $`v_2=(0,1,0,-1)`$ y $`v_3=(1,3,3,3)`$ son linealmente dependientes. **b)** Escribí cada uno como combinación de los otros dos. **c)** Hallá una base del subespacio que generan.

<details>
<summary><b>Ver solución</b></summary>

**a)** $`v_1+v_2=(1,3,3,3)=v_3,`$ entonces $`v_1+v_2-v_3=0`$ con coeficientes que no son todos cero. **Son dependientes.**

**b)** $`v_3=v_1+v_2;`$ $`v_1=v_3-v_2;`$ $`v_2=v_3-v_1.`$

**c)** $`v_3`$ sobra, y $`v_1`$ y $`v_2`$ no son proporcionales. **Base: {(1, 2, 3, 4), (0, 1, 0, −1)}. Dimensión 2.**

</details>

---

### Ejercicio 3

$`(3,1,-1)`$ es solución del sistema $`\alpha x+y+z=3;`$ $`2x+\beta y+2z=6;`$ $`x-y+\gamma z=1.`$ **a)** Hallá $`\alpha,`$ $`\beta`$ y $`\gamma.`$ **b)** Calculá el determinante de la matriz de coeficientes. **c)** Hallá todas las soluciones y mostrá tres.

<details>
<summary><b>Ver solución</b></summary>

**a)** Reemplazamos la solución en cada ecuación:

- $`3\alpha+1-1=3,`$ entonces $`\alpha=1.`$
- $`6+\beta-2=6,`$ entonces $`\beta=2.`$
- $`3-1-\gamma=1,`$ entonces $`\gamma=1.`$

**b)** La segunda fila, $`(2,2,2),`$ es el doble de la primera. **El determinante es 0.**

**c)** Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 1 & 1 & 3 \\ 2 & 2 & 2 & 6 \\ 1 & -1 & 1 & 1\end{bmatrix}`$

F₂ → F₂ − 2F₁; F₃ → F₃ − F₁:

$`\begin{bmatrix}1 & 1 & 1 & 3 \\ 0 & 0 & 0 & 0 \\ 0 & -2 & 0 & -2\end{bmatrix}`$

F₂ ↔ F₃; F₂ → F₂/(−2):

$`\begin{bmatrix}1 & 1 & 1 & 3 \\ 0 & 1 & 0 & 1 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁ − F₂:

$`\begin{bmatrix}1 & 0 & 1 & 2 \\ 0 & 1 & 0 & 1 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

**Sistema compatible indeterminado (SCI): tiene infinitas soluciones.**

$`x = 2 - z;`$ $`y = 1,`$ con $`z`$ libre.

Tres soluciones: **(3, 1, −1)**, **(2, 1, 0)** y **(1, 1, 1)**.

</details>

---

### Ejercicio 4

Sea $`A = \begin{bmatrix}1 & 2 \\ 3 & 4\end{bmatrix}`$ y sea $`S`$ el conjunto de las matrices $`B`$ de $`2\times 2`$ tales que $`AB=BA.`$

**a)** Mostrá tres elementos de $`S.`$

**b)** Probá que $`S`$ es un subespacio.

**c)** Hallá la forma general de las matrices de $`S`$ y mostrá otros tres elementos.

<details>
<summary><b>Ver solución</b></summary>

**a)** La matriz nula, la identidad y la propia $`A`$ conmutan con $`A.`$

**b)** La nula está en $`S.`$ Si $`AB=BA`$ y $`AC=CA,`$ entonces $`A(B+C)`$ $`=AB+AC`$ $`=BA+CA`$ $`=(B+C)A.`$ Y si $`r`$ es un número, $`A(rB)=r(AB)=r(BA)=(rB)A.`$ La suma y los múltiplos quedan en $`S`$: **es un subespacio**.

**c)** Escribimos $`B = \begin{bmatrix}x & y \\ z & w\end{bmatrix}`$ y calculamos:

$`AB - BA`$ $`= \begin{bmatrix}- 3 y + 2 z & 2 w - 2 x - 3 y \\ - 3 w + 3 x + 3 z & 3 y - 2 z\end{bmatrix}`$

Igualamos a cero. De la primera entrada, $`z=\frac{3}{2}y.`$ De la segunda, $`w=x+\frac{3}{2}y.`$ Con eso las otras dos también se anulan. **Forma general:**

$`B = \begin{bmatrix}x & y \\ \frac{3 y}{2} & x + \frac{3 y}{2}\end{bmatrix},`$ con $`x`$ e $`y`$ libres.

Por ejemplo, con $`(x,y)`$ igual a $`(2,0),`$ $`(0,2)`$ y $`(1,-2)`$:

$`\begin{bmatrix}2 & 0 \\ 0 & 2\end{bmatrix},`$ $`\begin{bmatrix}0 & 2 \\ 3 & 3\end{bmatrix},`$ $`\begin{bmatrix}1 & -2 \\ -3 & -2\end{bmatrix}.`$

</details>
