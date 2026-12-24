# Final integrador · 2025 · Tema II

[← Volver al índice](../../README.md) · [Descargar en PDF](2025-tema-ii.pdf)

Modelo histórico UNAHUR. Fuente de referencia: Examen integrador de Álgebra Lineal 1401, Tema II, 2025.. Consignas abreviadas/reformuladas; no se adjunta el original.

> Material de estudio no oficial, elaborado con asistencia de IA. Las consignas se reformulan.

---

### Ejercicio 1

Encontrar a para que (−a,a,1,1) pertenezca al generado de (1,2,1,1),(1,0,1,−1),(1,0,1,0).

<details>
<summary><b>Ver solución</b></summary>

Toda combinación satisface primera coordenada=tercera, así −a=1 y **a=−1**. Para ese valor, el sistema de coeficientes confirma pertenencia:

**Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 1 & 1 & 1 \\ 2 & 0 & 0 & -1 \\ 1 & 1 & 1 & 1 \\ 1 & -1 & 0 & 1\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & - \frac{1}{2} \\ 0 & 1 & 0 & - \frac{3}{2} \\ 0 & 0 & 1 & 3 \\ 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F2 ← F2 − (2)F1; F3 ← F3 − (1)F1; F4 ← F4 − (1)F1; F2 ← F2/(-2); F1 ← F1 − (1)F2; F4 ← F4 − (-2)F2; F3 ↔ F4; F2 ← F2 − (1)F3.

Rangos: r(A)=3, r([A|b])=3, incógnitas=3. **SCD**. Solución: $`\left( - \frac{1}{2}, \  - \frac{3}{2}, \  3\right)`$. Se verifica sustituyendo en las ecuaciones originales.

</details>

---

### Ejercicio 2

Determinar si los vectores (4, -1, 3), (2, 2, -1), (2, 7, -6) forman base; si no, hallar base del generado.

<details>
<summary><b>Ver solución</b></summary>

Columnas generadoras: $`\begin{bmatrix}4 & 2 & 2 \\ -1 & 2 & 7 \\ 3 & -1 & -6\end{bmatrix}`$. Reducida: $`\begin{bmatrix}1 & 0 & -1 \\ 0 & 1 & 3 \\ 0 & 0 & 0\end{bmatrix}`$. Pivotes en columnas 1, 2; rango 2. Base: (4, -1, 3), (2, 2, -1). Dimensión 2.

No es base de ℝ³ porque su rango es 2. No se requiere expresar el vector de la rama condicional.

</details>

---

### Ejercicio 3

Verdadero/falso: a) x+z=2, y+2w=5 define subespacio de ℝ⁴; b) (1,1,1) está generado por (2,8,2),(1,5,1); c) $`\begin{bmatrix}1 & 2 & 3 \\ 5 & k & 3 k \\ 3 & 6 & 9\end{bmatrix}`$ nunca es invertible.

<details>
<summary><b>Ver solución</b></summary>

**a) Falso:** no contiene el origen.

**b) Verdadero:** resolver 2c+d=1, 8c+5d=1; c=2, d=−3. Verificación: $`2(2,8,2)-3(1,5,1)=(1,1,1)`$.

**c) Verdadero:** tercera fila triple de la primera para todo k, rango menor que 3.

</details>

---

### Ejercicio 4

Diagonalizar $`\begin{bmatrix}6 & -3 \\ 2 & 1\end{bmatrix}`$ y calcular A¹⁰.

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Resolver det(λI − A)=0 y luego (A−λI)v=0.

Polinomio: $`\left(λ - 4\right) \left(λ - 3\right)`$.

- λ = 3; multiplicidad algebraica 1; base del autoespacio: (1, 1).
- λ = 4; multiplicidad algebraica 1; base del autoespacio: (3/2, 1).

P = $`\begin{bmatrix}1 & 3 \\ 1 & 2\end{bmatrix}`$, D = $`\begin{bmatrix}3 & 0 \\ 0 & 4\end{bmatrix}`$, P⁻¹ = $`\begin{bmatrix}-2 & 3 \\ 1 & -1\end{bmatrix}`$. Por lo tanto A=PDP⁻¹. A^10 = PD^10P⁻¹ = $`\begin{bmatrix}3027630 & -2968581 \\ 1979054 & -1920005\end{bmatrix}`$.

</details>
