# Final integrador · 2025 · Tema II

[← Volver al índice](../../README.md) · [Descargar en PDF](2025-tema-ii.pdf)

Modelo tomado en la UNAHUR (Álgebra Lineal, 2025). No se incluye el examen original.

> Material de un estudiante, no oficial, elaborado con asistencia de IA. Las consignas están reformuladas. Puede tener errores.

---

### Ejercicio 1

Hallá $`a`$ para que $`(-a,a,1,1)`$ pertenezca al subespacio generado por $`(1,2,1,1),`$ $`(1,0,1,-1)`$ y $`(1,0,1,0).`$

<details>
<summary><b>Ver solución</b></summary>

En los tres generadores la primera coordenada es igual a la tercera, así que en cualquier combinación pasa lo mismo. Entonces $`-a=1,`$ o sea $`a=-1.`$

Falta ver que con ese valor el vector $`(1,-1,1,1)`$ realmente se obtiene. Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 1 & 1 & 1 \\ 2 & 0 & 0 & -1 \\ 1 & 1 & 1 & 1 \\ 1 & -1 & 0 & 1\end{bmatrix}`$

F₂ → F₂ − 2F₁; F₃ → F₃ − F₁; F₄ → F₄ − F₁:

$`\begin{bmatrix}1 & 1 & 1 & 1 \\ 0 & -2 & -2 & -3 \\ 0 & 0 & 0 & 0 \\ 0 & -2 & -1 & 0\end{bmatrix}`$

F₂ → −F₂; F₄ → F₄ + F₂:

$`\begin{bmatrix}1 & 1 & 1 & 1 \\ 0 & 2 & 2 & 3 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 1 & 3\end{bmatrix}`$

F₃ ↔ F₄:

$`\begin{bmatrix}1 & 1 & 1 & 1 \\ 0 & 2 & 2 & 3 \\ 0 & 0 & 1 & 3 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁ − F₃; F₂ → F₂ − 2F₃:

$`\begin{bmatrix}1 & 1 & 0 & -2 \\ 0 & 2 & 0 & -3 \\ 0 & 0 & 1 & 3 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → 2F₁ − F₂:

$`\begin{bmatrix}2 & 0 & 0 & -1 \\ 0 & 2 & 0 & -3 \\ 0 & 0 & 1 & 3 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁/2; F₂ → F₂/2:

$`\begin{bmatrix}1 & 0 & 0 & - \frac{1}{2} \\ 0 & 1 & 0 & - \frac{3}{2} \\ 0 & 0 & 1 & 3 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`c_{1} = - \frac{1}{2},\quad c_{2} = - \frac{3}{2},\quad c_{3} = 3`$

**Entonces** (1, −1, 1, 1) = −(1/2)·(1, 2, 1, 1) − (3/2)·(1, 0, 1, −1) + 3·(1, 0, 1, 0).

**a = −1.**

</details>

---

### Ejercicio 2

¿Forman una base de $`\mathbb{R}^3`$ los vectores $`(4,-1,3),`$ $`(2,2,-1)`$ y $`(2,7,-6)`$? Si no, hallá una base del subespacio que generan.

<details>
<summary><b>Ver solución</b></summary>

Ponemos los vectores como columnas y reducimos: $`\begin{bmatrix}4 & 2 & 2 \\ -1 & 2 & 7 \\ 3 & -1 & -6\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & -1 \\ 0 & 1 & 3 \\ 0 & 0 & 0\end{bmatrix}.`$

Hay pivotes en las columnas 1 y 2. **Base:** {(4, −1, 3), (2, 2, −1)}. **Dimensión:** 2.

**No forman una base de** $`\mathbb{R}^3`$: hacen falta tres vectores independientes y acá hay solo dos. La relación entre ellos es v₁ − 3v₂ + v₃ = 0.

</details>

---

### Ejercicio 3

¿Verdadero o falso? Justificá.

**a)** Los $`(x,y,z,w)`$ que cumplen $`x+z=2;`$ $`y+2w=5`$ forman un subespacio de $`\mathbb{R}^4.`$

**b)** $`(1,1,1)`$ pertenece al subespacio generado por $`(2,8,2)`$ y $`(1,5,1).`$

**c)** La matriz $`\begin{bmatrix}1 & 2 & 3 \\ 5 & k & 3 k \\ 3 & 6 & 9\end{bmatrix}`$ no es inversible para ningún $`k.`$

<details>
<summary><b>Ver solución</b></summary>

**a)** **Falso.** El vector nulo no cumple $`x+z=2.`$

**b)** **Verdadero.** $`2(2,8,2)-3(1,5,1)`$ $`=(4-3,\ 16-15,\ 4-3)`$ $`=(1,1,1).`$

**c)** **Verdadero.** La tercera fila es el triple de la primera, así que el determinante es 0 para todo $`k.`$

</details>

---

### Ejercicio 4

Diagonalizá $`A = \begin{bmatrix}6 & -3 \\ 2 & 1\end{bmatrix}`$ y calculá $`A^{10}.`$

<details>
<summary><b>Ver solución</b></summary>

$`\det(\lambda I - A) = \begin{vmatrix}\lambda - 6 & 3 \\ -2 & \lambda - 1\end{vmatrix}`$ = $`\left(\lambda - 4\right) \left(\lambda - 3\right).`$

**Autovalores:** $`3`$ (simple), $`4`$ (simple).

**Para** $`\lambda = 3`$: $`A - \lambda I = \begin{bmatrix}3 & -3 \\ 2 & -2\end{bmatrix}`$ → $`\begin{bmatrix}1 & -1 \\ 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(1,\ 1)`$ (dimensión 1).

**Para** $`\lambda = 4`$: $`A - \lambda I = \begin{bmatrix}2 & -3 \\ 2 & -3\end{bmatrix}`$ → $`\begin{bmatrix}1 & - \frac{3}{2} \\ 0 & 0\end{bmatrix}.`$ Base del autoespacio: $`(3,\ 2)`$ (dimensión 1).

Con $`P = \begin{bmatrix}1 & 3 \\ 1 & 2\end{bmatrix},`$ $`D = \begin{bmatrix}3 & 0 \\ 0 & 4\end{bmatrix}`$ y $`P^{-1} = \begin{bmatrix}-2 & 3 \\ 1 & -1\end{bmatrix}`$ vale $`A = PDP^{-1}.`$

Por eso $`A^{10} = PD^{10}P^{-1}`$ = $`\begin{bmatrix}3027630 & -2968581 \\ 1979054 & -1920005\end{bmatrix}.`$

</details>
