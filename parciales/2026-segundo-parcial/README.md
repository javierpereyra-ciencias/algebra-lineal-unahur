# Segundo parcial · Primer cuatrimestre de 2026

[← Volver al índice](../../README.md) · [Descargar en PDF](2026-segundo-parcial.pdf)

Modelo tomado en la UNAHUR (Álgebra Lineal, primer cuatrimestre de 2026). No se incluye el examen original.

> Material de un estudiante, no oficial, elaborado con asistencia de IA. Las consignas están reformuladas. Puede tener errores.

---

### Ejercicio 1

La recta $`L`$ es $`X = (\frac{5}{6},\ -1,\ \frac{14}{3}) + t\,(\frac{1}{2},\ - \frac{3}{5},\ \frac{14}{5})`$ y el plano $`\pi`$ pasa por $`(1,1,-1)`$ con normal $`(3,-2,1).`$ **a)** ¿Son subespacios de $`\mathbb{R}^3`$? **b)** Hallá la intersección.

<details>
<summary><b>Ver solución</b></summary>

**a)** Son subespacios si pasan por el origen.

- La recta: con $`t=-\frac{5}{3}`$ las tres coordenadas dan cero. **Es subespacio.**
- El plano: su ecuación es $`3x-2y+z=3-2-1=0,`$ que el origen cumple. **Es subespacio.**

**b)** Al reemplazar la recta en el plano queda $`\frac{11 t}{2} + \frac{55}{6} = 0,`$ o sea $`t = - \frac{5}{3}.`$ **Se cortan en el punto (0, 0, 0).** Es decir, solo tienen en común el origen.

</details>

---

### Ejercicio 2

Sea $`S`$ el subespacio generado por $`(1,-1,5),`$ $`(2,3,1)`$ y $`(-1,-9,13).`$ **a)** Hallá su dimensión y una ecuación que lo describa. **b)** ¿Pertenecen a $`S`$ los vectores $`u=(2,4,-1)`$ y $`w=(1,1,3)`$?

<details>
<summary><b>Ver solución</b></summary>

**a)** Ponemos los vectores como columnas y reducimos: $`\begin{bmatrix}1 & 2 & -1 \\ -1 & 3 & -9 \\ 5 & 1 & 13\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 3 \\ 0 & 1 & -2 \\ 0 & 0 & 0\end{bmatrix}.`$

Hay pivotes en las columnas 1 y 2. **Base:** {(1, −1, 5), (2, 3, 1)}. **Dimensión:** 2.

Es un plano por el origen. Una normal es el producto vectorial de los dos vectores de la base, que es proporcional a $`(16,\ -9,\ -5).`$ **Ecuación:** $`16 x - 9 y - 5 z=0.`$

**b)** Reemplazamos en la ecuación:

- $`u`$ da $`1`$: **no pertenece**.
- $`w`$ da $`-8`$: **no pertenece**.

</details>

---

### Ejercicio 3

¿Son linealmente independientes las matrices $`A = \begin{bmatrix}2 & -1 \\ 4 & 0\end{bmatrix},`$ $`B = \begin{bmatrix}0 & -3 \\ 1 & 5\end{bmatrix},`$ $`C = \begin{bmatrix}4 & 1 \\ 7 & -5\end{bmatrix}`$? Si no lo son, escribí una como combinación de las otras.

<details>
<summary><b>Ver solución</b></summary>

Leemos cada matriz por filas y la ponemos como columna. Llamamos v₁, v₂, v₃ a $`A,`$ $`B`$ y $`C.`$

$`\begin{bmatrix}2 & 0 & 4 \\ -1 & -3 & 1 \\ 4 & 1 & 7 \\ 0 & 5 & -5\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 2 \\ 0 & 1 & -1 \\ 0 & 0 & 0 \\ 0 & 0 & 0\end{bmatrix}.`$ Hay 2 pivotes para 3 vectores: son **linealmente dependientes (LD)**. Por ejemplo, 2v₁ − v₂ − v₃ = 0.

Despejando: **C = 2A − B**.

</details>

---

### Ejercicio 4

Sea $`S`$ el subespacio generado por $`(1,4,-2),`$ $`(2,1,\alpha)`$ y $`(-1,\alpha,2).`$ ¿Para qué valores de $`\alpha`$ tiene dimensión 1, 2 o 3? Hallá una base en cada caso posible.

<details>
<summary><b>Ver solución</b></summary>

Ponemos los vectores como columnas y calculamos el determinante:

$`\begin{vmatrix}1 & 2 & -1 \\ 4 & 1 & \alpha \\ -2 & \alpha & 2\end{vmatrix}`$ $`= -\alpha^2 - 8\alpha - 16`$ $`= -(\alpha + 4)^2`$

- **Dimensión 3** si $`\alpha\neq -4`$: el determinante no es cero y los tres vectores forman una base.
- **Dimensión 2** si $`\alpha=-4`$: el determinante es cero, pero los dos primeros vectores no son proporcionales. Una base es $`(1,4,-2),`$ $`(2,1,-4).`$
- **Dimensión 1: nunca**, porque los dos primeros vectores no son proporcionales para ningún $`\alpha.`$

</details>

---

### Ejercicio 5

¿Verdadero o falso? Justificá.

**a)** $`\mathbb{R}^2`$ sin el punto $`(1,2)`$ es un subespacio de $`\mathbb{R}^2.`$

**b)** Si a un conjunto linealmente dependiente se le agrega un vector, sigue siendo dependiente.

**c)** Tres vectores linealmente independientes de $`\mathbb{R}^3`$ forman una base.

**d)** Las soluciones de una ecuación lineal homogénea no nula con 100 incógnitas forman un subespacio de dimensión 99.

<details>
<summary><b>Ver solución</b></summary>

**a)** **Falso.** $`(-1,-2)`$ está en el conjunto, pero al multiplicarlo por $`-1`$ da $`(1,2),`$ que no está.

**b)** **Verdadero.** La misma combinación que daba cero sigue dando cero si al vector nuevo se le pone coeficiente 0.

**c)** **Verdadero.** El espacio tiene dimensión 3, así que tres vectores independientes ya lo generan.

**d)** **Verdadero.** Una ecuación no nula da rango 1, y la dimensión es $`100-1=99.`$

</details>
