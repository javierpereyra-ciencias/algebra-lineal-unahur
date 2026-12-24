# Primer parcial · 2024

[← Volver al índice](../../README.md) · [Descargar en PDF](2024-primer-parcial.pdf)

Modelo histórico UNAHUR. Fuente de referencia: Primer Parcial Álgebra Lineal, primer cuatrimestre 2024.. Consignas abreviadas/reformuladas; no se adjunta el original.

> Material de estudio no oficial, elaborado con asistencia de IA. Las consignas se reformulan.

---

### Ejercicio 1

Calcular la inversa por Gauss–Jordan de $`\begin{bmatrix}1 & 1 & 1 \\ 1 & 3 & 3 \\ 1 & 3 & 4\end{bmatrix}`$ y resolver Ax=(1,1,1)ᵀ.

<details>
<summary><b>Ver solución</b></summary>

Determinante: 2. Reducimos $`\begin{bmatrix}1 & 1 & 1 & 1 & 0 & 0 \\ 1 & 3 & 3 & 0 & 1 & 0 \\ 1 & 3 & 4 & 0 & 0 & 1\end{bmatrix}`$ por F2 ← F2 − (1)F1; F3 ← F3 − (1)F1; F2 ← F2/(2); F1 ← F1 − (1)F2; F3 ← F3 − (2)F2; F2 ← F2 − (1)F3. Obtenemos $`\begin{bmatrix}1 & 0 & 0 & \frac{3}{2} & - \frac{1}{2} & 0 \\ 0 & 1 & 0 & - \frac{1}{2} & \frac{3}{2} & -1 \\ 0 & 0 & 1 & 0 & -1 & 1\end{bmatrix}`$. **Inversa:** $`\begin{bmatrix}\frac{3}{2} & - \frac{1}{2} & 0 \\ - \frac{1}{2} & \frac{3}{2} & -1 \\ 0 & -1 & 1\end{bmatrix}`$. Se verifica AA⁻¹=I.

Aplicamos A⁻¹b: $`\begin{bmatrix}1 \\ 0 \\ 0\end{bmatrix}`$.

</details>

---

### Ejercicio 2

Construir las matrices elementales que triangularizan $`\begin{bmatrix}2 & 1 & 0 \\ 3 & \frac{5}{2} & 1 \\ -2 & 3 & 0\end{bmatrix}`$ y su producto M.

<details>
<summary><b>Ver solución</b></summary>

Eliminamos a₂₁ con F₂←F₂−3/2F₁; a₃₁ con F₃←F₃+F₁; a₃₂ con F₃←F₃−4F₂.

E₂₁=$`\begin{bmatrix}1 & 0 & 0 \\ - \frac{3}{2} & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}`$, E₃₁=$`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 1 & 0 & 1\end{bmatrix}`$, E₃₂=$`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & -4 & 1\end{bmatrix}`$.

M=E₃₂E₃₁E₂₁=$`\begin{bmatrix}1 & 0 & 0 \\ - \frac{3}{2} & 1 & 0 \\ 7 & -4 & 1\end{bmatrix}`$. U=MA=$`\begin{bmatrix}2 & 1 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & -4\end{bmatrix}`$. El orden del producto importa.

</details>

---

### Ejercicio 3

Determinar si los conjuntos en ℝ³ definidos por 2b₁−b₂+3b₃=0 y b₁b₂=0 son subespacios.

<details>
<summary><b>Ver solución</b></summary>

**a)** Sí: núcleo del funcional (b₁,b₂,b₃)↦2b₁−b₂+3b₃; contiene 0 y es cerrado por combinaciones lineales.

**b)** No: (1,0,0) y (0,1,0) pertenecen, su suma (1,1,0) no.

</details>

---

### Ejercicio 4

Escalonar [A|b] con A=$`\begin{bmatrix}1 & -1 & 2 & 4 & 6 \\ 1 & -1 & 3 & 7 & 11 \\ 0 & 0 & 1 & 3 & 5\end{bmatrix}`$ y b=$`\begin{bmatrix}1 \\ 2 \\ 1\end{bmatrix}`$; hallar solución particular y especiales del homogéneo.

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & -1 & 2 & 4 & 6 & 1 \\ 1 & -1 & 3 & 7 & 11 & 2 \\ 0 & 0 & 1 & 3 & 5 & 1\end{bmatrix}`$ → $`\begin{bmatrix}1 & -1 & 0 & -2 & -4 & -1 \\ 0 & 0 & 1 & 3 & 5 & 1 \\ 0 & 0 & 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F2 ← F2 − (1)F1; F1 ← F1 − (2)F2; F3 ← F3 − (1)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=5. **SCI**. Solución: $`\left( x_{2} + 2 x_{4} + 4 x_{5} - 1, \  x_{2}, \  - 3 x_{4} - 5 x_{5} + 1, \  x_{4}, \  x_{5}\right)`$. Variables libres: x_2, x_4, x_5. Se verifica sustituyendo en las ecuaciones originales.

Pivotes: x₁,x₃; libres: x₂,x₄,x₅. Particular (-1, 0, 1, 0, 0). Base de soluciones homogéneas: (1, 1, 0, 0, 0), (2, 0, -3, 1, 0), (4, 0, -5, 0, 1). La solución general es la particular más una combinación lineal de estos tres vectores.

</details>
