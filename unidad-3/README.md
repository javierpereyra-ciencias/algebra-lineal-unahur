# Unidad 3 · Determinantes

[← Volver al índice](../README.md) · [Descargar en PDF](unidad-3.pdf)

Guía 2026, ejercicios 3.1–3.10.

> Material de estudio no oficial, elaborado con asistencia de IA. Las consignas se reformulan.

---

## Lo que hay que saber

det(AB)=det A·det B; det(Aᵀ)=det A; det(cA)=cⁿdet A; det(A⁻¹)=1/det A; A invertible ⇔ det A≠0. Cambiar dos filas invierte signo y sumar un múltiplo de otra fila conserva el determinante.

---

## Problemas básicos



---

### Ejercicio 3.1

Calcular los seis determinantes mediante expansión y propiedades.

- **1.** $`\begin{bmatrix}3 & -1 \\ 2 & 5\end{bmatrix}`$
- **2.** $`\begin{bmatrix}0 & 4 \\ -3 & 2\end{bmatrix}`$
- **3.** $`\begin{bmatrix}2 & 1 & 2 \\ 0 & 3 & -1 \\ 4 & 1 & 1\end{bmatrix}`$
- **4.** $`\begin{bmatrix}2 & 4 & 3 \\ -1 & 3 & 1 \\ 4 & 1 & 2\end{bmatrix}`$
- **5.** $`\begin{bmatrix}1 & 1 & -2 & 4 \\ 0 & 1 & 1 & 3 \\ 2 & 2 & -4 & 8 \\ 3 & 4 & 2 & -1\end{bmatrix}`$
- **6.** $`\begin{bmatrix}-1 & 1 & 2 & 1 \\ 0 & 3 & 2 & -1 \\ 1 & 4 & 2 & 1 \\ 3 & 1 & 3 & 2\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**a.** $`\begin{bmatrix}3 & -1 \\ 2 & 5\end{bmatrix}`$ → Desarrollo por la primera fila: (3)·(1)·(5) + (-1)·(-1)·(2) = **17**.

**b.** $`\begin{bmatrix}0 & 4 \\ -3 & 2\end{bmatrix}`$ → Desarrollo por la primera fila: (0)·(1)·(2) + (4)·(-1)·(-3) = **12**.

**c.** $`\begin{bmatrix}2 & 1 & 2 \\ 0 & 3 & -1 \\ 4 & 1 & 1\end{bmatrix}`$ → Desarrollo por la primera fila: (2)·(1)·(4) + (1)·(-1)·(4) + (2)·(1)·(-12) = **-20**.

**d.** $`\begin{bmatrix}2 & 4 & 3 \\ -1 & 3 & 1 \\ 4 & 1 & 2\end{bmatrix}`$ → Desarrollo por la primera fila: (2)·(1)·(5) + (4)·(-1)·(-6) + (3)·(1)·(-13) = **-5**.

**e.** $`\begin{bmatrix}1 & 1 & -2 & 4 \\ 0 & 1 & 1 & 3 \\ 2 & 2 & -4 & 8 \\ 3 & 4 & 2 & -1\end{bmatrix}`$ → Desarrollo por la primera fila: (1)·(1)·(82) + (1)·(-1)·(74) + (-2)·(1)·(32) + (4)·(-1)·(-14) = **0**.

**f.** $`\begin{bmatrix}-1 & 1 & 2 & 1 \\ 0 & 3 & 2 & -1 \\ 1 & 4 & 2 & 1 \\ 3 & 1 & 3 & 2\end{bmatrix}`$ → Desarrollo por la primera fila: (-1)·(1)·(-21) + (1)·(-1)·(5) + (2)·(1)·(14) + (1)·(-1)·(-13) = **57**.

</details>

---

### Ejercicio 3.2

Matrices de orden 3, det A=2 y det B=4: calcular cuatro determinantes.

a) det(3B⁻¹); b) det(−2AᵀB); c) det((3Bᵀ)⁻¹); d) det(B⁻¹(Aᵀ)⁻¹).

<details>
<summary><b>Ver solución</b></summary>

a) det(3B⁻¹)=27/4. b) det(−2AᵀB)=−8·2·4=−64. c) det((3Bᵀ)⁻¹)=1/(27·4)=1/108. d) det(B⁻¹(Aᵀ)⁻¹)=1/(4·2)=1/8.

</details>

---

### Ejercicio 3.3

Hallar α si det(AB)=−96 con A=$`\begin{bmatrix}1 & -1 & 2 \\ 3 & 1 & 4 \\ 0 & -2 & 5\end{bmatrix}`$ y B=$`\begin{bmatrix}2 & -2 & 3 \\ a & -1 & 4 \\ 2 & a & -2\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

det A=16, det B=$`3 a^{2} - 12 a - 6`$. Resolver det A·det B=−96: [0, 4].

</details>

---

### Ejercicio 3.4

Hallar α si det(A+B)=0, A=$`\begin{bmatrix}- a & 2 \\ 2 a & 5\end{bmatrix}`$, B=$`\begin{bmatrix}-1 & a \\ 0 & -2\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

A+B=$`\begin{bmatrix}- a - 1 & a + 2 \\ 2 a & 3\end{bmatrix}`$, det=$`- \left(a + 3\right) \left(2 a + 1\right)`$. La ecuación tiene soluciones reales: [-3, -1/2]. Si la lista es vacía, el discriminante es negativo; no existe α real.

</details>

---

### Ejercicio 3.5

A=$`\begin{bmatrix}1 & 2 & 3 \\ 0 & -1 & 0 \\ 2 & 3 & 4\end{bmatrix}`$, det B=4; si det(A⁻¹·2B·Cᵀ)=−48, hallar det C.

<details>
<summary><b>Ver solución</b></summary>

det A=2. Por propiedades −48=(1/2)·2³·4·det C. Entonces det C=-3.

</details>

---

## Problemas avanzados



---

### Ejercicio 3.6

A de orden 3 tiene det A=−10. Evaluar los tres reordenamientos de filas/columnas de la guía.

Para A con filas r₁,r₂,r₃: a) transponer y duplicar la primera columna; b) filas (r₃,r₁,2r₁+r₂); c) filas (r₂,r₁,−2r₃+r₁).

<details>
<summary><b>Ver solución</b></summary>

a) Transponer A y multiplicar primera columna por 2: −20. b) Orden original de filas (1,2,3) pasa a (3,1,2), permutación par; después F₃←F₃+2F₂: −10. c) Intercambiar las dos primeras filas invierte el signo y multiplicar tercera por −2 da 10·(−2)=−20; sumar la segunda a la tercera no cambia el resultado.

</details>

---

### Ejercicio 3.7

Justificar V/F de las propiedades propuestas.

a) det(A+B)=det A+det B; b) invertible ⇒ det A=0; c) producto de invertibles invertible; d) det(AAᵀ)=(det A)²; e) det A=1/det(A⁻¹); f) determinantes iguales ⇒ matrices iguales; g) suma de invertibles invertible; h) αA invertible para todo α; i) det A·det B=1 ⇒ B=A⁻¹; j) det A·det B=1 ⇒ ambas invertibles.

<details>
<summary><b>Ver solución</b></summary>

a) F: A=B=I₂, det(2I₂)=4≠2. b) F: invertible exige det≠0. c) V: (AB)⁻¹=B⁻¹A⁻¹. d) V: det(AAᵀ)=(det A)². e) V: det(A⁻¹)=1/det(A), así que 1/det(A⁻¹)=det(A) (para A invertible). f) F: I₂ y diag(2,1/2) tienen det 1. g) F: I y −I suman cero. h) F: α=0. i) F: A=I, B=diag(2,1/2). j) V: producto 1 implica ambos determinantes no nulos.

</details>

---

### Ejercicio 3.8

Cuándo es singular la matriz $`\begin{bmatrix}- a & a - 1 & a + 1 \\ 1 & 2 & 3 \\ 2 - a & a + 3 & a + 7\end{bmatrix}`$?

<details>
<summary><b>Ver solución</b></summary>

F₃=F₁+2F₂ para todo α. Luego det A=0, singular para **todo α real**.

</details>

---

### Ejercicio 3.9

Clasificar por k el sistema A=$`\begin{bmatrix}1 & 1 & 1 \\ 2 & k & 1 \\ 3 & 1 & k\end{bmatrix}`$, b=$`\begin{bmatrix}1 \\ 2 \\ k + 2\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

det A=$`\left(k - 4\right) \left(k - 1\right)`$. SCD fuera de [1, 4].

Para k=1: **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 1 & 1 & 1 \\ 2 & 1 & 1 & 2 \\ 3 & 1 & 1 & 3\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 1 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F2 ← F2 − (2)F1; F3 ← F3 − (3)F1; F2 ← F2/(-1); F1 ← F1 − (1)F2; F3 ← F3 − (-2)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=3. **SCI**. Solución: $`\left( 1, \  - x_{3}, \  x_{3}\right)`$. Variables libres: x_3. Se verifica sustituyendo en las ecuaciones originales.

Para k=4: **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 1 & 1 & 1 \\ 2 & 4 & 1 & 2 \\ 3 & 1 & 4 & 6\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & \frac{3}{2} & 0 \\ 0 & 1 & - \frac{1}{2} & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}`$.

Operaciones: F2 ← F2 − (2)F1; F3 ← F3 − (3)F1; F2 ← F2/(2); F1 ← F1 − (1)F2; F3 ← F3 − (-2)F2; F3 ← F3/(3); F1 ← F1 − (1)F3.

Rangos: r(A)=2, r([A|b])=3, incógnitas=3. Hay una fila contradictoria; **SI (sin solución)**.

</details>

---

### Ejercicio 3.10

Clasificar por k el sistema opcional A=$`\begin{bmatrix}1 & 1 & 1 \\ 1 & k & 1 \\ 1 & 1 & k^{2}\end{bmatrix}`$, b=$`\begin{bmatrix}1 \\ 1 \\ k\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

det A=$`\left(k - 1\right)^{2} \left(k + 1\right)`$. SCD fuera de [-1, 1].

Para k=-1: **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 1 & 1 & 1 \\ 1 & -1 & 1 & 1 \\ 1 & 1 & 1 & -1\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}`$.

Operaciones: F2 ← F2 − (1)F1; F3 ← F3 − (1)F1; F2 ← F2/(-2); F1 ← F1 − (1)F2; F3 ← F3/(-2); F1 ← F1 − (1)F3.

Rangos: r(A)=2, r([A|b])=3, incógnitas=3. Hay una fila contradictoria; **SI (sin solución)**.

Para k=1: **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 1 & 1 & 1 \\ 1 & 1 & 1 & 1 \\ 1 & 1 & 1 & 1\end{bmatrix}`$ → $`\begin{bmatrix}1 & 1 & 1 & 1 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F2 ← F2 − (1)F1; F3 ← F3 − (1)F1.

Rangos: r(A)=1, r([A|b])=1, incógnitas=3. **SCI**. Solución: $`\left( - x_{2} - x_{3} + 1, \  x_{2}, \  x_{3}\right)`$. Variables libres: x_2, x_3. Se verifica sustituyendo en las ecuaciones originales.

</details>
