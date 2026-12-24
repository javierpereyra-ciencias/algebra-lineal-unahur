# Matemática II · Primer parcial · 2023 · Tema 2

[← Volver al índice](../../README.md) · [Descargar en PDF](2023-tema-2.pdf)

Modelo histórico UNAHUR. Fuente de referencia: Primer parcial Matemática II 755, Tema 2, 2023.. Consignas abreviadas/reformuladas; no se adjunta el original.

> Material de estudio no oficial, elaborado con asistencia de IA. Las consignas se reformulan.

---

### Ejercicio 1

Invertir $`\begin{bmatrix}2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2\end{bmatrix}`$ y calcular el determinante.

<details>
<summary><b>Ver solución</b></summary>

Determinante: 4. Reducimos $`\begin{bmatrix}2 & -1 & 0 & 1 & 0 & 0 \\ -1 & 2 & -1 & 0 & 1 & 0 \\ 0 & -1 & 2 & 0 & 0 & 1\end{bmatrix}`$ por F1 ← F1/(2); F2 ← F2 − (-1)F1; F2 ← F2/(3/2); F1 ← F1 − (-1/2)F2; F3 ← F3 − (-1)F2; F3 ← F3/(4/3); F1 ← F1 − (-1/3)F3; F2 ← F2 − (-2/3)F3. Obtenemos $`\begin{bmatrix}1 & 0 & 0 & \frac{3}{4} & \frac{1}{2} & \frac{1}{4} \\ 0 & 1 & 0 & \frac{1}{2} & 1 & \frac{1}{2} \\ 0 & 0 & 1 & \frac{1}{4} & \frac{1}{2} & \frac{3}{4}\end{bmatrix}`$. **Inversa:** $`\begin{bmatrix}\frac{3}{4} & \frac{1}{2} & \frac{1}{4} \\ \frac{1}{2} & 1 & \frac{1}{2} \\ \frac{1}{4} & \frac{1}{2} & \frac{3}{4}\end{bmatrix}`$. Se verifica AA⁻¹=I.

Desarrollo por la primera fila: (2)·(1)·(3) + (-1)·(-1)·(-2) + (0)·(1)·(1) = **4**.

</details>

---

### Ejercicio 2

Clasificar el sistema x−2y+4z=α; 2x+3y−z=β; 3x+y+3z=γ.

<details>
<summary><b>Ver solución</b></summary>

La tercera fila es suma de las dos primeras. Si γ≠α+β, SI; si γ=α+β, SCI porque las dos primeras filas son LI. SCD imposible. Ejemplo (1,2,3): **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & -2 & 4 & 1 \\ 2 & 3 & -1 & 2 \\ 3 & 1 & 3 & 3\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & \frac{10}{7} & 1 \\ 0 & 1 & - \frac{9}{7} & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F2 ← F2 − (2)F1; F3 ← F3 − (3)F1; F2 ← F2/(7); F1 ← F1 − (-2)F2; F3 ← F3 − (7)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=3. **SCI**. Solución: $`\left( 1 - \frac{10 x_{3}}{7}, \  \frac{9 x_{3}}{7}, \  x_{3}\right)`$. Variables libres: x_3. Se verifica sustituyendo en las ecuaciones originales. Es recta.

</details>

---

### Ejercicio 3

Si F₁−F₂=F₃, decidir compatibilidad de Ax=(3,2,−1)ᵀ e inversibilidad.

<details>
<summary><b>Ver solución</b></summary>

3−2=1≠−1, SI. Filas LD, det A=0, no invertible.

</details>

---

### Ejercicio 4

Resolver 6x≡3 (mód 21).

<details>
<summary><b>Ver solución</b></summary>

mcd=3. Reducimos a 2x≡1 (mód 7); x≡4 (mód 7). Módulo 21: **4,11,18**.

</details>

---

### Ejercicio 5

Probar por inducción $`\sum_{k=0}^n(3+5k)=\frac{(n+1)(6+5n)}2`$.

<details>
<summary><b>Ver solución</b></summary>

**Base:** n=0: 3=3. **Paso inductivo:** suponemos la identidad para n y sumamos $`3+5(n+1)`$. Entonces

$`\frac{(n+1)(6+5n)+2(8+5n)}2=\frac{(n+2)(11+5n)}2`$.

Como 11+5n=6+5(n+1), obtenemos la identidad para n+1. Por inducción, vale para todo n natural.

</details>
