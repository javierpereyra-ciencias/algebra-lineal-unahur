# Segundo parcial · 2024

[← Volver al índice](../../README.md) · [Descargar en PDF](2024-segundo-parcial.pdf)

Modelo histórico UNAHUR. Fuente de referencia: Segundo Parcial Álgebra Lineal, primer cuatrimestre 2024.. Consignas abreviadas/reformuladas; no se adjunta el original.

> Material de estudio no oficial, elaborado con asistencia de IA. Las consignas se reformulan.

---

### Ejercicio 1

Obtener una base entera, dimensión e interpretación geométrica de las soluciones de x−2y+3z=0, x+y+z=0.

<details>
<summary><b>Ver solución</b></summary>

Restamos la segunda a la primera: −3y+2z=0. Si y=2t, z=3t; x=−5t. Entonces S=span{(−5,2,3)}, dimensión 1; recta por el origen.

</details>

---

### Ejercicio 2

Diagonalizar $`\begin{bmatrix}1 & 2 \\ 2 & 4\end{bmatrix}`$ y hallar A¹⁰⁰.

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Resolver det(λI − A)=0 y luego (A−λI)v=0.

Polinomio: $`λ \left(λ - 5\right)`$.

- λ = 0; multiplicidad algebraica 1; base del autoespacio: (-2, 1).
- λ = 5; multiplicidad algebraica 1; base del autoespacio: (1/2, 1).

P = $`\begin{bmatrix}-2 & 1 \\ 1 & 2\end{bmatrix}`$, D = $`\begin{bmatrix}0 & 0 \\ 0 & 5\end{bmatrix}`$, P⁻¹ = $`\begin{bmatrix}- \frac{2}{5} & \frac{1}{5} \\ \frac{1}{5} & \frac{2}{5}\end{bmatrix}`$. Por lo tanto A=PDP⁻¹. Para $`A^{100}=PD^{100}P^{-1}`$, se eleva cada autovalor a 100 sin expandir los enteros enormes.

También A²=5A, luego A¹⁰⁰=5⁹⁹A (forma exacta compacta).

</details>

---

### Ejercicio 3

Obtener determinante, adjunta e inversa de $`\begin{bmatrix}1 & -2 & 3 \\ -3 & 1 & 2 \\ 3 & 2 & -1\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

Desarrollo por la primera fila: (1)·(1)·(-5) + (-2)·(-1)·(-3) + (3)·(1)·(-9) = **-38**.

Cofactores: $`\begin{bmatrix}-5 & 3 & -9 \\ 4 & -10 & -8 \\ -7 & -11 & -5\end{bmatrix}`$. Adjunta (transpuesta de cofactores): $`\begin{bmatrix}-5 & 4 & -7 \\ 3 & -10 & -11 \\ -9 & -8 & -5\end{bmatrix}`$. A⁻¹=Adj(A)/det(A)=$`\begin{bmatrix}\frac{5}{38} & - \frac{2}{19} & \frac{7}{38} \\ - \frac{3}{38} & \frac{5}{19} & \frac{11}{38} \\ \frac{9}{38} & \frac{4}{19} & \frac{5}{38}\end{bmatrix}`$. Se verifica A·Adj(A)=det(A)I.

</details>

---

### Ejercicio 4

T lineal envía (1,0,1),(1,1,0),(1,1,1) a (3,−3),(3,1),(4,−2). Hallar T(1,8,−2).

<details>
<summary><b>Ver solución</b></summary>

Los tres vectores forman una base porque det(V)=1. Resolver Vc=z da c=(-7, 3, 5). Por linealidad T(z)=Wc=(8, 14).

</details>
