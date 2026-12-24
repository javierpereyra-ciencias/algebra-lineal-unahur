# Final integrador · 1C 2026

[← Volver al índice](../../README.md) · [Descargar en PDF](2026-1c.pdf)

Modelo histórico UNAHUR. Fuente de referencia: Integrador 1C 2026, Álgebra Lineal 1401.. Consignas abreviadas/reformuladas; no se adjunta el original.

> Material de estudio no oficial, elaborado con asistencia de IA. Las consignas se reformulan.

---

### Ejercicio 1

Plano por (1,1,1),(3,−2,1),(−1,−6,−3) y recta (3,−2,1)+λ(−6,4,−2). ¿Son subespacios? Hallar el plano y la intersección.

<details>
<summary><b>Ver solución</b></summary>

Normal=(Q−P)×(R−P)=(12, 8, -20). Normal (12, 8, -20), ecuación 12*x + 8*y - 20*z=0. Vectorial: (1, 1, 1)+u(-2/3, 1, 0)+v(5/3, 0, 1). El origen sí pertenece al plano. La recta contiene el origen porque λ=1/2 da (0,0,0) en las tres coordenadas. El parámetro se cancela: la recta está contenida en el plano.

</details>

---

### Ejercicio 2

Probar LD de v₁=(1,2,3,4), v₂=(0,1,0,−1), v₃=(1,3,3,3), expresar cada uno por los otros dos y dar una base.

<details>
<summary><b>Ver solución</b></summary>

v₃=v₁+v₂, v₁=v₃−v₂, v₂=v₃−v₁. Los dos primeros son LI porque no son proporcionales; sirven como base. Dimensión 2.

</details>

---

### Ejercicio 3

(3,1,−1) resuelve αx+y+z=3; 2x+βy+2z=6; x−y+γz=1. Hallar parámetros, determinante y conjunto solución.

<details>
<summary><b>Ver solución</b></summary>

Sustituimos: 3α=3, 4+β=6, 2−γ=1 ⇒ α=1, β=2, γ=1. det A=0 (F₂=2F₁). **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 1 & 1 & 3 \\ 2 & 2 & 2 & 6 \\ 1 & -1 & 1 & 1\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 1 & 2 \\ 0 & 1 & 0 & 1 \\ 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F2 ← F2 − (2)F1; F3 ← F3 − (1)F1; F2 ↔ F3; F2 ← F2/(-2); F1 ← F1 − (1)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=3. **SCI**. Solución: $`\left( 2 - x_{3}, \  1, \  x_{3}\right)`$. Variables libres: x_3. Se verifica sustituyendo en las ecuaciones originales. Tres soluciones: (3,1,−1), (2,1,0), (1,1,1).

</details>

---

### Ejercicio 4

Con A=$`\begin{bmatrix}1 & 2 \\ 3 & 4\end{bmatrix}`$, estudiar S={B∈M₂₂: AB=BA}: tres ejemplos evidentes, prueba de subespacio, forma general y tres ejemplos adicionales.

<details>
<summary><b>Ver solución</b></summary>

a) 0, I, A conmutan con A. b) Si AB=BA y AC=CA, A(rB+sC)=rBA+sCA=(rB+sC)A: cerrado; contiene 0. c) AB−BA=$`\begin{bmatrix}- 3 y + 2 z & 2 w - 2 x - 3 y \\ - 3 w + 3 x + 3 z & 3 y - 2 z\end{bmatrix}`$=0. Igualando entradas: 2z−3y=0, 2w−2x−3y=0 (las restantes son redundantes). Entonces z=3y/2, w=x+3y/2. B=$`\begin{bmatrix}x & y \\ \frac{3 y}{2} & x + \frac{3 y}{2}\end{bmatrix}`$. Ejemplos: B=2I, B=A+I, B=2A. Se verifica que conmutan por distributividad.

</details>
