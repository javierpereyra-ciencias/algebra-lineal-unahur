# Segundo parcial · 1C 2026

[← Volver al índice](../../README.md) · [Descargar en PDF](2026-segundo-parcial.pdf)

Modelo histórico UNAHUR. Fuente de referencia: Segundo_pacial 1C 2026, Álgebra Lineal 1401.. Consignas abreviadas/reformuladas; no se adjunta el original.

> Material de estudio no oficial, elaborado con asistencia de IA. Las consignas se reformulan.

---

### Ejercicio 1

L=(5/6, -1, 14/3)+λ(1/2, -3/5, 14/5), plano por (1,1,−1) con normal (3,−2,1). Decidir si son subespacios y hallar la intersección.

<details>
<summary><b>Ver solución</b></summary>

L contiene el origen con λ=−5/3. El plano satisface 3x−2y+z=0, contiene el origen. Son subespacios. Sustituimos en el plano: 11/2t=-55/6; t=-5/3. Punto (0, 0, 0). La intersección es el subespacio {0}, dimensión cero.

</details>

---

### Ejercicio 2

S=span{(1,−1,5),(2,3,1),(−1,−9,13)}. Obtener ecuación de pertenencia, dimensión y decidir para u=(2,4,−1), w=(1,1,3).

<details>
<summary><b>Ver solución</b></summary>

Columnas generadoras: $`\begin{bmatrix}1 & 2 & -1 \\ -1 & 3 & -9 \\ 5 & 1 & 13\end{bmatrix}`$. Reducida: $`\begin{bmatrix}1 & 0 & 3 \\ 0 & 1 & -2 \\ 0 & 0 & 0\end{bmatrix}`$. Pivotes en columnas 1, 2; rango 2. Base: (1, -1, 5), (2, 3, 1). Dimensión 2. Normal al generado: (-16, 9, 5), ecuación $`- 16 b_{1} + 9 b_{2} + 5 b_{3}`$=0. u da -1; w da 8. Pertenecen si y solo si el resultado es cero.

</details>

---

### Ejercicio 3

Determinar LI/LD de $`\begin{bmatrix}2 & -1 \\ 4 & 0\end{bmatrix}`$, $`\begin{bmatrix}0 & -3 \\ 1 & 5\end{bmatrix}`$, $`\begin{bmatrix}4 & 1 \\ 7 & -5\end{bmatrix}`$; si LD, expresar una por las restantes.

<details>
<summary><b>Ver solución</b></summary>

**1.** $`\begin{bmatrix}2 & 0 & 4 \\ -1 & -3 & 1 \\ 4 & 1 & 7 \\ 0 & 5 & -5\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 2 \\ 0 & 1 & -1 \\ 0 & 0 & 0 \\ 0 & 0 & 0\end{bmatrix}`$. Rango=2, número de vectores=3. **LD**. Relación no trivial: coeficientes (-2, 1, 1). La tercera es dos veces la primera menos la segunda.

</details>

---

### Ejercicio 4

Determinar α para dimensiones 1, 2 y 3 del generado de (1,4,−2),(2,1,α),(−1,α,2), con bases.

<details>
<summary><b>Ver solución</b></summary>

Las dos primeras columnas son siempre LI (menor −7). Dimensión 1 imposible. det A=$`- \left(a + 4\right)^{2}`$. Fuera de [-4], dimensión 3 con base el conjunto original. Para [-4], dimensión 2 y una base es {(1,4,−2),(2,1,α)}.

</details>

---

### Ejercicio 5

V/F: ℝ² sin (1,2) es subespacio; agregar un vector a un conjunto LD conserva dependencia; tres LI de ℝ³ forman base; una ecuación homogénea no nula en ℝ¹⁰⁰ tiene núcleo de dim 99.

<details>
<summary><b>Ver solución</b></summary>

a) F: (−1,−2) pertenece pero su opuesto no. b) V: extensión de una relación no trivial con coeficiente 0. c) V: LI y cardinal igual a la dimensión. d) V: rango 1, por rango–nulidad 100−1=99.

</details>
