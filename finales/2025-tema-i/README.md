# Final integrador · 2025 · Tema I

[← Volver al índice](../../README.md) · [Descargar en PDF](2025-tema-i.pdf)

Modelo tomado en la UNAHUR (Álgebra Lineal, 2025). No se incluye el examen original.

> Material de un estudiante, no oficial, elaborado con asistencia de IA. Las consignas están reformuladas. Puede tener errores.

---

### Ejercicio 1

Según el enunciado, las películas *Titanic*, *Ryan* y *Bastardos* suman 17 premios. *Ryan* ganó cinco veces lo que *Bastardos*, y *Titanic* ganó el doble que *Ryan* más uno. ¿Cuántos premios ganó cada una?

<details>
<summary><b>Ver solución</b></summary>

Llamamos $`x,`$ $`y,`$ $`z`$ a los premios de *Titanic*, *Ryan* y *Bastardos*. Las condiciones son:

$`x-2y=1;`$ $`y-5z=0;`$ $`x+y+z=17`$

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & -2 & 0 & 1 \\ 0 & 1 & -5 & 0 \\ 1 & 1 & 1 & 17\end{bmatrix}`$

F₃ → F₃ − F₁:

$`\begin{bmatrix}1 & -2 & 0 & 1 \\ 0 & 1 & -5 & 0 \\ 0 & 3 & 1 & 16\end{bmatrix}`$

F₃ → F₃ − 3F₂:

$`\begin{bmatrix}1 & -2 & 0 & 1 \\ 0 & 1 & -5 & 0 \\ 0 & 0 & 16 & 16\end{bmatrix}`$

F₃ → F₃/16:

$`\begin{bmatrix}1 & -2 & 0 & 1 \\ 0 & 1 & -5 & 0 \\ 0 & 0 & 1 & 1\end{bmatrix}`$

F₂ → F₂ + 5F₃:

$`\begin{bmatrix}1 & -2 & 0 & 1 \\ 0 & 1 & 0 & 5 \\ 0 & 0 & 1 & 1\end{bmatrix}`$

F₁ → F₁ + 2F₂:

$`\begin{bmatrix}1 & 0 & 0 & 11 \\ 0 & 1 & 0 & 5 \\ 0 & 0 & 1 & 1\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`x = 11,\quad y = 5,\quad z = 1`$

**Verificación.** $`11 - 2 \cdot 5 = 1;`$ $`5 - 5 \cdot 1 = 0;`$ $`11 + 5 + 1 = 17.`$

***Titanic* ganó 11; *Ryan*, 5; y *Bastardos*, 1.**

</details>

---

### Ejercicio 2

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

### Ejercicio 3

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

### Ejercicio 4

¿Con cuáles de estos vectores $`w`$ el conjunto $`(1,1,-1),`$ $`(1,-1,2),`$ $`w`$ es una base de $`\mathbb{R}^3`$?

**a)** $`w=(-5,\ -1,\ -1)`$

**b)** $`w=(0,\ 0,\ 0)`$

**c)** $`w=(1,\ 0,\ -1)`$

<details>
<summary><b>Ver solución</b></summary>

Tres vectores del espacio forman una base cuando el determinante que arman no es cero.

**a)** $`\begin{vmatrix}1 & 1 & -5 \\ 1 & -1 & -1 \\ -1 & 2 & -1\end{vmatrix} = 0.`$ **No sirve:** quedan dependientes.

**b)** $`\begin{vmatrix}1 & 1 & 0 \\ 1 & -1 & 0 \\ -1 & 2 & 0\end{vmatrix} = 0.`$ **No sirve:** quedan dependientes.

**c)** $`\begin{vmatrix}1 & 1 & 1 \\ 1 & -1 & 0 \\ -1 & 2 & -1\end{vmatrix} = 3.`$ **Sirve:** los tres son independientes.

</details>
