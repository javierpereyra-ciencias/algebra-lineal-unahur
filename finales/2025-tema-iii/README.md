# Final integrador · 2025 · Tema III

[← Volver al índice](../../README.md) · [Descargar en PDF](2025-tema-iii.pdf)

Modelo tomado en la UNAHUR (Álgebra Lineal, 2025). No se incluye el examen original.

> Material de un estudiante, no oficial, elaborado con asistencia de IA. Las consignas están reformuladas. Puede tener errores.

---

### Ejercicio 1

Hallá $`k`$ para que el sistema $`x+5y-2z=1;`$ $`2x+9y+z=-1;`$ $`x+6y+kz=4`$ tenga infinitas soluciones, y resolvelo.

<details>
<summary><b>Ver solución</b></summary>

Escalonamos: F₂ → F₂ − 2F₁ da $`-y+5z=-3,`$ y F₃ → F₃ − F₁ da $`y+(k+2)z=3.`$ Sumamos esas dos:

$`(k+7)z=0`$

Si $`k\neq -7,`$ entonces $`z=0`$ y la solución es única. Para tener infinitas soluciones tiene que ser **k = −7**.

Con ese valor resolvemos. Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 5 & -2 & 1 \\ 2 & 9 & 1 & -1 \\ 1 & 6 & -7 & 4\end{bmatrix}`$

F₂ → F₂ − 2F₁; F₃ → F₃ − F₁:

$`\begin{bmatrix}1 & 5 & -2 & 1 \\ 0 & -1 & 5 & -3 \\ 0 & 1 & -5 & 3\end{bmatrix}`$

F₂ → −F₂; F₃ → F₃ − F₂:

$`\begin{bmatrix}1 & 5 & -2 & 1 \\ 0 & 1 & -5 & 3 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁ − 5F₂:

$`\begin{bmatrix}1 & 0 & 23 & -14 \\ 0 & 1 & -5 & 3 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

**Sistema compatible indeterminado (SCI): tiene infinitas soluciones.**

$`x = - 23 z - 14;`$ $`y = 5 z + 3,`$ con $`z`$ libre.

</details>

---

### Ejercicio 2

**a)** Hallá los valores de $`x`$ para los que $`A`$ $`= \begin{bmatrix}0 & 1 & -1 & 0 \\ 1 & 2 & 1 & 3 \\ 0 & 2 & 0 & x \\ 0 & -4 & x & -2\end{bmatrix}`$ es inversible.

**b)** Calculá $`\det(4B^{-1})`$ si $`B`$ es de $`5\times 5`$ y $`\det B=6.`$

<details>
<summary><b>Ver solución</b></summary>

**a)** Desarrollamos por la primera columna, que tiene un solo número distinto de cero (el 1 de la fila 2, con signo −):

$`\det A`$ $`= -\begin{vmatrix}1 & -1 & 0 \\ 2 & 0 & x \\ -4 & x & -2\end{vmatrix}`$ $`= x^{2} - 4 x + 4`$ $`= \left(x - 2\right)^{2}`$

Se anula solo cuando $`x=2.`$ **A es inversible para todo x ≠ 2.**

**b)** El 4 sale una vez por cada una de las cinco filas: $`\det(4B^{-1}) = 4^5 \cdot \frac{1}{\det B} = \frac{1024}{6} = \frac{512}{3}.`$

</details>

---

### Ejercicio 3

¿Forman una base de $`\mathbb{R}^3`$ los vectores $`(4,-1,3),`$ $`(2,2,-1)`$ y $`(2,7,-6)`$? Si no, hallá una base del subespacio que generan.

<details>
<summary><b>Ver solución</b></summary>

Ponemos los vectores como columnas y reducimos: $`\begin{bmatrix}4 & 2 & 2 \\ -1 & 2 & 7 \\ 3 & -1 & -6\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & -1 \\ 0 & 1 & 3 \\ 0 & 0 & 0\end{bmatrix}.`$

Hay pivotes en las columnas 1 y 2. **Base:** {(4, −1, 3), (2, 2, −1)}. **Dimensión:** 2.

**No forman una base de** $`\mathbb{R}^3`$: hacen falta tres vectores independientes y acá hay solo dos. La relación entre ellos es v₁ − 3v₂ + v₃ = 0.

</details>

---

### Ejercicio 4

Hallá los autoespacios de $`A = \begin{bmatrix}6 & -3 \\ 2 & 1\end{bmatrix},`$ diagonalizala y calculá $`A^{10}.`$

<details>
<summary><b>Ver solución</b></summary>

$`\det(\lambda I - A) = \begin{vmatrix}\lambda - 6 & 3 \\ -2 & \lambda - 1\end{vmatrix}`$ = $`\left(\lambda - 4\right) \left(\lambda - 3\right).`$

**Autovalores:** $`3`$ (simple), $`4`$ (simple).

**Para** $`\lambda = 3`$: $`A - \lambda I = \begin{bmatrix}3 & -3 \\ 2 & -2\end{bmatrix}`$ → $`\begin{bmatrix}1 & -1 \\ 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ 1)`$ (dimensión 1).

**Para** $`\lambda = 4`$: $`A - \lambda I = \begin{bmatrix}2 & -3 \\ 2 & -3\end{bmatrix}`$ → $`\begin{bmatrix}1 & - \frac{3}{2} \\ 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(3,\ 2)`$ (dimensión 1).

Con $`P = \begin{bmatrix}1 & 3 \\ 1 & 2\end{bmatrix},`$ $`D = \begin{bmatrix}3 & 0 \\ 0 & 4\end{bmatrix}`$ y $`P^{-1} = \begin{bmatrix}-2 & 3 \\ 1 & -1\end{bmatrix}`$ vale $`A = PDP^{-1}.`$

Por eso $`A^{10} = PD^{10}P^{-1}`$ = $`\begin{bmatrix}3027630 & -2968581 \\ 1979054 & -1920005\end{bmatrix}.`$

</details>
