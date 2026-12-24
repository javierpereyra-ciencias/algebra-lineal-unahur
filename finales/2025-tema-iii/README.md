# Final integrador · 2025 · Tema III

[← Volver al índice](../../README.md) · [Descargar en PDF](2025-tema-iii.pdf)

Modelo histórico UNAHUR. Fuente de referencia: Examen integrador de Álgebra Lineal 1401, Tema III, 2025.. Consignas abreviadas/reformuladas; no se adjunta el original.

> Material de estudio no oficial, elaborado con asistencia de IA. Las consignas se reformulan.

---

### Ejercicio 1

Determinar k para que x+5y−2z=1, 2x+9y+z=−1, x+6y+kz=4 sea SCI; resolver.

<details>
<summary><b>Ver solución</b></summary>

Restar 2F₁ a F₂ da −y+5z=−3; restar F₁ a F₃ da y+(k+2)z=3. Sumando: (k+7)z=0. Para infinitas soluciones **k=−7**, con rangos 2. **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 5 & -2 & 1 \\ 2 & 9 & 1 & -1 \\ 1 & 6 & -7 & 4\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 23 & -14 \\ 0 & 1 & -5 & 3 \\ 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F2 ← F2 − (2)F1; F3 ← F3 − (1)F1; F2 ← F2/(-1); F1 ← F1 − (5)F2; F3 ← F3 − (1)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=3. **SCI**. Solución: $`\left( - 23 x_{3} - 14, \  5 x_{3} + 3, \  x_{3}\right)`$. Variables libres: x_3. Se verifica sustituyendo en las ecuaciones originales.

</details>

---

### Ejercicio 2

Encontrar dominio de inversibilidad de $`\begin{bmatrix}0 & 1 & -1 & 0 \\ 1 & 2 & 1 & 3 \\ 0 & 2 & 0 & x \\ 0 & -4 & x & -2\end{bmatrix}`$; calcular det(4B⁻¹) con B de orden 5 y det B=6.

<details>
<summary><b>Ver solución</b></summary>

Por expansión por la primera columna, det(A)=$`\left(x - 2\right)^{2}`$. Es invertible exactamente cuando este polinomio no se anula: x≠2.

Para B de orden 5, det(4B⁻¹)=4⁵/det(B)=1024/6=**512/3**.

</details>

---

### Ejercicio 3

Decidir si (4, -1, 3), (2, 2, -1), (2, 7, -6) es una base y hallar el generado.

<details>
<summary><b>Ver solución</b></summary>

Columnas generadoras: $`\begin{bmatrix}4 & 2 & 2 \\ -1 & 2 & 7 \\ 3 & -1 & -6\end{bmatrix}`$. Reducida: $`\begin{bmatrix}1 & 0 & -1 \\ 0 & 1 & 3 \\ 0 & 0 & 0\end{bmatrix}`$. Pivotes en columnas 1, 2; rango 2. Base: (4, -1, 3), (2, 2, -1). Dimensión 2.

No es base de ℝ³ porque su rango es 2. No se requiere expresar el vector de la rama condicional.

</details>

---

### Ejercicio 4

Hallar los autoespacios, diagonalizar $`\begin{bmatrix}6 & -3 \\ 2 & 1\end{bmatrix}`$ y calcular A¹⁰.

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Resolver det(λI − A)=0 y luego (A−λI)v=0.

Polinomio: $`\left(λ - 4\right) \left(λ - 3\right)`$.

- λ = 3; multiplicidad algebraica 1; base del autoespacio: (1, 1).
- λ = 4; multiplicidad algebraica 1; base del autoespacio: (3/2, 1).

P = $`\begin{bmatrix}1 & 3 \\ 1 & 2\end{bmatrix}`$, D = $`\begin{bmatrix}3 & 0 \\ 0 & 4\end{bmatrix}`$, P⁻¹ = $`\begin{bmatrix}-2 & 3 \\ 1 & -1\end{bmatrix}`$. Por lo tanto A=PDP⁻¹. A^10 = PD^10P⁻¹ = $`\begin{bmatrix}3027630 & -2968581 \\ 1979054 & -1920005\end{bmatrix}`$.

</details>
