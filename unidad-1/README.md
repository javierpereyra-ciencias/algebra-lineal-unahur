# Unidad 1 · Sistemas de ecuaciones lineales

[← Volver al índice](../README.md) · [Descargar en PDF](unidad-1.pdf)

Guía de problemas de Álgebra Lineal 2026, numeración 1.1–1.17.

> Material de estudio no oficial, elaborado con asistencia de IA. Las consignas se reformulan.

---

## Lo que hay que saber

- Gauss elimina debajo de los pivotes; Gauss–Jordan también arriba.
- Rouché–Frobenius: si los rangos difieren, SI; si son iguales al número de incógnitas, SCD; si son iguales y menores, SCI.
- Un sistema homogéneo siempre admite el cero. Es no trivial si y solo si tiene variables libres.

---

## Problemas básicos

Intentá cada inciso antes de abrirlo.

---

### Ejercicio 1.1

¿(8,1,2) satisface x+2y−3z=4?

<details>
<summary><b>Ver solución</b></summary>

Sustitución: 8+2−6=4. **Sí**.

</details>

---

### Ejercicio 1.2

Comprobar (3,2,1,0) y (1,2,4,5) en x₁+2x₂−4x₃+x₄=3.

<details>
<summary><b>Ver solución</b></summary>

u: 3+4−4+0=3, sí. v: 1+4−16+5=−6, no.

</details>

---

### Ejercicio 1.3

Parametrizar cada ecuación y obtener tres soluciones particulares.

- **1.** $`2 x_{1} - 4 x_{2}=0`$
- **2.** $`3 x_{1} - \frac{x_{2}}{2}=9`$
- **3.** $`x_{1} + x_{2} + x_{3}=1`$
- **4.** $`13 x_{1} - 26 x_{2} + 39 x_{3}=13`$

<details>
<summary><b>Ver solución</b></summary>

**1.** - $`2 x_{1} - 4 x_{2}=0`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}2 & -4 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & -2 & 0\end{bmatrix}`$.

Operaciones: F1 ← F1/(2).

Rangos: r(A)=1, r([A|b])=1, incógnitas=2. **SCI**. Solución: $`\left( 2 x_{2}, \  x_{2}\right)`$. Variables libres: x_2. Se verifica sustituyendo en las ecuaciones originales.

 Ejemplos: (0, 0); (2, 1); (4, 2)

**2.** - $`3 x_{1} - \frac{x_{2}}{2}=9`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}3 & - \frac{1}{2} & 9\end{bmatrix}`$ → $`\begin{bmatrix}1 & - \frac{1}{6} & 3\end{bmatrix}`$.

Operaciones: F1 ← F1/(3).

Rangos: r(A)=1, r([A|b])=1, incógnitas=2. **SCI**. Solución: $`\left( \frac{x_{2}}{6} + 3, \  x_{2}\right)`$. Variables libres: x_2. Se verifica sustituyendo en las ecuaciones originales.

 Ejemplos: (3, 0); (19/6, 1); (10/3, 2)

**3.** - $`x_{1} + x_{2} + x_{3}=1`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 1 & 1 & 1\end{bmatrix}`$ → $`\begin{bmatrix}1 & 1 & 1 & 1\end{bmatrix}`$.

Operaciones: ya reducida.

Rangos: r(A)=1, r([A|b])=1, incógnitas=3. **SCI**. Solución: $`\left( - x_{2} - x_{3} + 1, \  x_{2}, \  x_{3}\right)`$. Variables libres: x_2, x_3. Se verifica sustituyendo en las ecuaciones originales.

 Ejemplos: (1, 0, 0); (-1, 1, 1); (-3, 2, 2)

**4.** - $`13 x_{1} - 26 x_{2} + 39 x_{3}=13`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}13 & -26 & 39 & 13\end{bmatrix}`$ → $`\begin{bmatrix}1 & -2 & 3 & 1\end{bmatrix}`$.

Operaciones: F1 ← F1/(13).

Rangos: r(A)=1, r([A|b])=1, incógnitas=3. **SCI**. Solución: $`\left( 2 x_{2} - 3 x_{3} + 1, \  x_{2}, \  x_{3}\right)`$. Variables libres: x_2, x_3. Se verifica sustituyendo en las ecuaciones originales.

 Ejemplos: (1, 0, 0); (0, 1, 1); (-1, 2, 2)

</details>

---

### Ejercicio 1.4

Traducir los cuatro sistemas a matrices aumentadas.

- **1.** $`x_{1} - 2 x_{2}=0`$; $`3 x_{1} + 4 x_{2}=-1`$; $`2 x_{1} - x_{2}=3`$
- **2.** $`x_{1} + x_{3}=1`$; $`- x_{1} + 2 x_{2} - x_{3}=3`$
- **3.** $`x_{1} + x_{3}=1`$; $`2 x_{2} - x_{3} + x_{5}=2`$; $`2 x_{3} + x_{4}=3`$
- **4.** $`x_{1}=1`$; $`x_{2}=2`$

<details>
<summary><b>Ver solución</b></summary>

**a.** $`x_{1} - 2 x_{2}=0`$; $`3 x_{1} + 4 x_{2}=-1`$; $`2 x_{1} - x_{2}=3`$ → $`\begin{bmatrix}1 & -2 & 0 \\ 3 & 4 & -1 \\ 2 & -1 & 3\end{bmatrix}`$

**b.** $`x_{1} + x_{3}=1`$; $`- x_{1} + 2 x_{2} - x_{3}=3`$ → $`\begin{bmatrix}1 & 0 & 1 & 1 \\ -1 & 2 & -1 & 3\end{bmatrix}`$

**c.** $`x_{1} + x_{3}=1`$; $`2 x_{2} - x_{3} + x_{5}=2`$; $`2 x_{3} + x_{4}=3`$ → $`\begin{bmatrix}1 & 0 & 1 & 0 & 0 & 1 \\ 0 & 2 & -1 & 0 & 1 & 2 \\ 0 & 0 & 2 & 1 & 0 & 3\end{bmatrix}`$

**d.** $`x_{1}=1`$; $`x_{2}=2`$ → $`\begin{bmatrix}1 & 0 & 1 \\ 0 & 1 & 2\end{bmatrix}`$

</details>

---

### Ejercicio 1.5

Reconstruir las ecuaciones a partir de las aumentadas.

- **1.** $`\begin{bmatrix}1 & 0 & -1 & 2 \\ 2 & 1 & 1 & 3 \\ 0 & -1 & 2 & 4\end{bmatrix}`$
- **2.** $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 1 & -1 & 1\end{bmatrix}`$
- **3.** $`\begin{bmatrix}1 & 2 & 3 & 4 & 5 \\ 5 & 4 & 3 & 2 & 1\end{bmatrix}`$
- **4.** $`\begin{bmatrix}1 & 0 & 0 & 0 & 1 \\ 0 & 1 & 0 & 0 & 2 \\ 0 & 0 & 1 & 0 & 3 \\ 0 & 0 & 0 & 1 & 4\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**1.** $`\begin{bmatrix}1 & 0 & -1 & 2 \\ 2 & 1 & 1 & 3 \\ 0 & -1 & 2 & 4\end{bmatrix}`$ → $`x_{1} - x_{3}=2`$; $`2 x_{1} + x_{2} + x_{3}=3`$; $`- x_{2} + 2 x_{3}=4`$

**2.** $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 1 & -1 & 1\end{bmatrix}`$ → $`x_{1}=0`$; $`x_{2}=0`$; $`x_{1} - x_{2}=1`$

**3.** $`\begin{bmatrix}1 & 2 & 3 & 4 & 5 \\ 5 & 4 & 3 & 2 & 1\end{bmatrix}`$ → $`x_{1} + 2 x_{2} + 3 x_{3} + 4 x_{4}=5`$; $`5 x_{1} + 4 x_{2} + 3 x_{3} + 2 x_{4}=1`$

**4.** $`\begin{bmatrix}1 & 0 & 0 & 0 & 1 \\ 0 & 1 & 0 & 0 & 2 \\ 0 & 0 & 1 & 0 & 3 \\ 0 & 0 & 0 & 1 & 4\end{bmatrix}`$ → $`x_{1}=1`$; $`x_{2}=2`$; $`x_{3}=3`$; $`x_{4}=4`$

</details>

---

### Ejercicio 1.6

Reconocer las seis matrices escalonadas de la guía.

- **1.** $`\begin{bmatrix}1 & 2 & 3 \\ 0 & 0 & 0 \\ 0 & 0 & 1\end{bmatrix}`$
- **2.** $`\begin{bmatrix}1 & -7 & 5 & 5 \\ 0 & 1 & 3 & 2\end{bmatrix}`$
- **3.** $`\begin{bmatrix}1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 0\end{bmatrix}`$
- **4.** $`\begin{bmatrix}1 & 3 & 0 & 2 & 0 \\ 1 & 0 & 2 & 2 & 0 \\ 0 & 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 & 0\end{bmatrix}`$
- **5.** $`\begin{bmatrix}2 & 3 & 4 \\ 0 & 1 & 2 \\ 0 & 0 & 3\end{bmatrix}`$
- **6.** $`\begin{bmatrix}0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

1. No: fila nula encima de fila no nula. 2. Sí: pivotes en columnas 1 y 2. 3. Sí: fila nula al final. 4. No: los dos primeros pivotes quedan en la columna 1. 5. Sí: pivotes 2, 1 y 3 (no deben ser necesariamente unos). 6. Sí: matriz nula.

</details>

---

### Ejercicio 1.7

Reconocer las seis matrices escalonadas reducidas.

- **1.** $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1\end{bmatrix}`$
- **2.** $`\begin{bmatrix}0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0\end{bmatrix}`$
- **3.** $`\begin{bmatrix}1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 0\end{bmatrix}`$
- **4.** $`\begin{bmatrix}1 & 2 & 0 & 3 & 0 \\ 0 & 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 & 0\end{bmatrix}`$
- **5.** $`\begin{bmatrix}1 & 0 & 0 & 5 \\ 0 & 0 & 1 & 3 \\ 0 & 1 & 0 & 4\end{bmatrix}`$
- **6.** $`\begin{bmatrix}1 & 0 & 3 & 1 \\ 0 & 1 & 2 & 4\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

1. No: fila nula intermedia. 2. No: pivotes desordenados. 3. No: hay un 1 encima del pivote de columna 2. 4. Sí: pivotes unitarios en columnas 1, 3 y 5, únicos en sus columnas. 5. No: pivotes en columnas 1, 3, 2. 6. Sí: las dos primeras columnas forman I₂.

</details>

---

### Ejercicio 1.8

Resolver y clasificar los 19 sistemas mediante eliminación. Se identifican por el inciso y las ecuaciones.

- **1.** $`- 6 x_{1} + 2 x_{2}=2`$; $`x_{1} + x_{2}=5`$
- **2.** $`2 x_{1} - x_{2}=3`$; $`4 x_{1} + 5 x_{2}=7`$
- **3.** $`- 6 x_{1} + 2 x_{2}=2`$; $`- 6 x_{1} - 4 x_{2}=-2`$
- **4.** $`6 x_{1} + 2 x_{2}=1`$; $`3 x_{1} + x_{2}=2`$
- **5.** $`- x_{2} - x_{3}=7`$; $`x_{1} + x_{3}=2`$; $`3 x_{1} + 2 x_{2}=-5`$
- **6.** $`x_{1} + x_{2} - x_{3}=0`$; $`2 x_{1} - 4 x_{2} + 3 x_{3}=0`$; $`- 5 x_{1} + 13 x_{2} - 10 x_{3}=0`$
- **7.** $`x_{1} + 2 x_{2}=-3`$; $`2 x_{1} + 3 x_{2} - 2 x_{3}=-10`$; $`- x_{1} + 6 x_{3}=9`$
- **8.** $`x_{1} + 3 x_{2} - x_{3}=4`$; $`- 2 x_{1} + x_{2} + 3 x_{3}=9`$; $`4 x_{1} + 2 x_{2} + x_{3}=11`$
- **9.** $`x_{1} + 2 x_{2} - x_{3}=4`$; $`2 x_{1} + 5 x_{2} + 2 x_{3}=9`$; $`x_{1} + 4 x_{2} + 7 x_{3}=6`$
- **10.** $`x_{2} - 2 x_{3}=-5`$; $`2 x_{1} - x_{2} + x_{3}=-2`$; $`4 x_{1} - x_{2}=-4`$
- **11.** $`x_{1} + x_{3}=0`$; $`x_{1} + x_{2} - x_{3}=0`$; $`x_{1} - x_{2} + 3 x_{3}=0`$
- **12.** $`x_{1} + x_{2} + 2 x_{3}=8`$; $`- x_{1} - 2 x_{2} + 3 x_{3}=1`$; $`3 x_{1} - 7 x_{2} + 4 x_{3}=10`$
- **13.** $`2 x_{1} + 2 x_{2} + 2 x_{3}=0`$; $`- 2 x_{1} + 5 x_{2} + 2 x_{3}=0`$; $`- 7 x_{1} + 7 x_{2} + x_{3}=0`$
- **14.** $`x_{1} - x_{2} + 2 x_{3} - x_{4}=-1`$; $`2 x_{1} + x_{2} - 2 x_{3} - 2 x_{4}=-2`$; $`- x_{1} + 2 x_{2} - 4 x_{3} + x_{4}=1`$; $`3 x_{1} - 3 x_{4}=-3`$
- **15.** $`2 x_{1} - 3 x_{2}=-2`$; $`2 x_{1} + x_{2}=1`$; $`3 x_{1} + 2 x_{2}=1`$
- **16.** $`3 x_{1} + 2 x_{2} - x_{3}=-15`$; $`5 x_{1} + 3 x_{2} + 2 x_{3}=0`$; $`3 x_{1} + x_{2} + 3 x_{3}=11`$; $`11 x_{1} + 7 x_{2}=-30`$
- **17.** $`4 x_{1} - 8 x_{2}=12`$; $`3 x_{1} - 6 x_{2}=9`$; $`- 2 x_{1} + 4 x_{2}=-6`$
- **18.** $`5 x_{1} + 2 x_{2} + 6 x_{3}=0`$; $`- 2 x_{1} + x_{2} + 3 x_{3}=0`$
- **19.** $`x_{1} - 2 x_{2} + x_{3} - 4 x_{4}=1`$; $`x_{1} + 3 x_{2} + 7 x_{3} + 2 x_{4}=2`$; $`x_{1} - 12 x_{2} - 11 x_{3} - 16 x_{4}=5`$

<details>
<summary><b>Ver solución</b></summary>

**Inciso 1.**

- $`- 6 x_{1} + 2 x_{2}=2`$; $`x_{1} + x_{2}=5`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}-6 & 2 & 2 \\ 1 & 1 & 5\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 1 \\ 0 & 1 & 4\end{bmatrix}`$.

Operaciones: F1 ← F1/(-6); F2 ← F2 − (1)F1; F2 ← F2/(4/3); F1 ← F1 − (-1/3)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=2. **SCD**. Solución: $`\left( 1, \  4\right)`$. Se verifica sustituyendo en las ecuaciones originales.

**Inciso 2.**

- $`2 x_{1} - x_{2}=3`$; $`4 x_{1} + 5 x_{2}=7`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}2 & -1 & 3 \\ 4 & 5 & 7\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & \frac{11}{7} \\ 0 & 1 & \frac{1}{7}\end{bmatrix}`$.

Operaciones: F1 ← F1/(2); F2 ← F2 − (4)F1; F2 ← F2/(7); F1 ← F1 − (-1/2)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=2. **SCD**. Solución: $`\left( \frac{11}{7}, \  \frac{1}{7}\right)`$. Se verifica sustituyendo en las ecuaciones originales.

**Inciso 3.**

- $`- 6 x_{1} + 2 x_{2}=2`$; $`- 6 x_{1} - 4 x_{2}=-2`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}-6 & 2 & 2 \\ -6 & -4 & -2\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & - \frac{1}{9} \\ 0 & 1 & \frac{2}{3}\end{bmatrix}`$.

Operaciones: F1 ← F1/(-6); F2 ← F2 − (-6)F1; F2 ← F2/(-6); F1 ← F1 − (-1/3)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=2. **SCD**. Solución: $`\left( - \frac{1}{9}, \  \frac{2}{3}\right)`$. Se verifica sustituyendo en las ecuaciones originales.

**Inciso 4.**

- $`6 x_{1} + 2 x_{2}=1`$; $`3 x_{1} + x_{2}=2`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}6 & 2 & 1 \\ 3 & 1 & 2\end{bmatrix}`$ → $`\begin{bmatrix}1 & \frac{1}{3} & 0 \\ 0 & 0 & 1\end{bmatrix}`$.

Operaciones: F1 ← F1/(6); F2 ← F2 − (3)F1; F2 ← F2/(3/2); F1 ← F1 − (1/6)F2.

Rangos: r(A)=1, r([A|b])=2, incógnitas=2. Hay una fila contradictoria; **SI (sin solución)**.

**Inciso 5.**

- $`- x_{2} - x_{3}=7`$; $`x_{1} + x_{3}=2`$; $`3 x_{1} + 2 x_{2}=-5`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}0 & -1 & -1 & 7 \\ 1 & 0 & 1 & 2 \\ 3 & 2 & 0 & -5\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & \frac{13}{5} \\ 0 & 1 & 0 & - \frac{32}{5} \\ 0 & 0 & 1 & - \frac{3}{5}\end{bmatrix}`$.

Operaciones: F1 ↔ F2; F3 ← F3 − (3)F1; F2 ← F2/(-1); F3 ← F3 − (2)F2; F3 ← F3/(-5); F1 ← F1 − (1)F3; F2 ← F2 − (1)F3.

Rangos: r(A)=3, r([A|b])=3, incógnitas=3. **SCD**. Solución: $`\left( \frac{13}{5}, \  - \frac{32}{5}, \  - \frac{3}{5}\right)`$. Se verifica sustituyendo en las ecuaciones originales.

**Inciso 6.**

- $`x_{1} + x_{2} - x_{3}=0`$; $`2 x_{1} - 4 x_{2} + 3 x_{3}=0`$; $`- 5 x_{1} + 13 x_{2} - 10 x_{3}=0`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 1 & -1 & 0 \\ 2 & -4 & 3 & 0 \\ -5 & 13 & -10 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & - \frac{1}{6} & 0 \\ 0 & 1 & - \frac{5}{6} & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F2 ← F2 − (2)F1; F3 ← F3 − (-5)F1; F2 ← F2/(-6); F1 ← F1 − (1)F2; F3 ← F3 − (18)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=3. **SCI**. Solución: $`\left( \frac{x_{3}}{6}, \  \frac{5 x_{3}}{6}, \  x_{3}\right)`$. Variables libres: x_3. Se verifica sustituyendo en las ecuaciones originales.

**Inciso 7.**

- $`x_{1} + 2 x_{2}=-3`$; $`2 x_{1} + 3 x_{2} - 2 x_{3}=-10`$; $`- x_{1} + 6 x_{3}=9`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 2 & 0 & -3 \\ 2 & 3 & -2 & -10 \\ -1 & 0 & 6 & 9\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & -15 \\ 0 & 1 & 0 & 6 \\ 0 & 0 & 1 & -1\end{bmatrix}`$.

Operaciones: F2 ← F2 − (2)F1; F3 ← F3 − (-1)F1; F2 ← F2/(-1); F1 ← F1 − (2)F2; F3 ← F3 − (2)F2; F3 ← F3/(2); F1 ← F1 − (-4)F3; F2 ← F2 − (2)F3.

Rangos: r(A)=3, r([A|b])=3, incógnitas=3. **SCD**. Solución: $`\left( -15, \  6, \  -1\right)`$. Se verifica sustituyendo en las ecuaciones originales.

**Inciso 8.**

- $`x_{1} + 3 x_{2} - x_{3}=4`$; $`- 2 x_{1} + x_{2} + 3 x_{3}=9`$; $`4 x_{1} + 2 x_{2} + x_{3}=11`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 3 & -1 & 4 \\ -2 & 1 & 3 & 9 \\ 4 & 2 & 1 & 11\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 1 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 3\end{bmatrix}`$.

Operaciones: F2 ← F2 − (-2)F1; F3 ← F3 − (4)F1; F2 ← F2/(7); F1 ← F1 − (3)F2; F3 ← F3 − (-10)F2; F3 ← F3/(45/7); F1 ← F1 − (-10/7)F3; F2 ← F2 − (1/7)F3.

Rangos: r(A)=3, r([A|b])=3, incógnitas=3. **SCD**. Solución: $`\left( 1, \  2, \  3\right)`$. Se verifica sustituyendo en las ecuaciones originales.

**Inciso 9.**

- $`x_{1} + 2 x_{2} - x_{3}=4`$; $`2 x_{1} + 5 x_{2} + 2 x_{3}=9`$; $`x_{1} + 4 x_{2} + 7 x_{3}=6`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 2 & -1 & 4 \\ 2 & 5 & 2 & 9 \\ 1 & 4 & 7 & 6\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & -9 & 2 \\ 0 & 1 & 4 & 1 \\ 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F2 ← F2 − (2)F1; F3 ← F3 − (1)F1; F1 ← F1 − (2)F2; F3 ← F3 − (2)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=3. **SCI**. Solución: $`\left( 9 x_{3} + 2, \  1 - 4 x_{3}, \  x_{3}\right)`$. Variables libres: x_3. Se verifica sustituyendo en las ecuaciones originales.

**Inciso 10.**

- $`x_{2} - 2 x_{3}=-5`$; $`2 x_{1} - x_{2} + x_{3}=-2`$; $`4 x_{1} - x_{2}=-4`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}0 & 1 & -2 & -5 \\ 2 & -1 & 1 & -2 \\ 4 & -1 & 0 & -4\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & - \frac{1}{2} & 0 \\ 0 & 1 & -2 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}`$.

Operaciones: F1 ↔ F2; F1 ← F1/(2); F3 ← F3 − (4)F1; F1 ← F1 − (-1/2)F2; F3 ← F3 − (1)F2; F3 ← F3/(5); F1 ← F1 − (-7/2)F3; F2 ← F2 − (-5)F3.

Rangos: r(A)=2, r([A|b])=3, incógnitas=3. Hay una fila contradictoria; **SI (sin solución)**.

**Inciso 11.**

- $`x_{1} + x_{3}=0`$; $`x_{1} + x_{2} - x_{3}=0`$; $`x_{1} - x_{2} + 3 x_{3}=0`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 0 & 1 & 0 \\ 1 & 1 & -1 & 0 \\ 1 & -1 & 3 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 1 & 0 \\ 0 & 1 & -2 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F2 ← F2 − (1)F1; F3 ← F3 − (1)F1; F3 ← F3 − (-1)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=3. **SCI**. Solución: $`\left( - x_{3}, \  2 x_{3}, \  x_{3}\right)`$. Variables libres: x_3. Se verifica sustituyendo en las ecuaciones originales.

**Inciso 12.**

- $`x_{1} + x_{2} + 2 x_{3}=8`$; $`- x_{1} - 2 x_{2} + 3 x_{3}=1`$; $`3 x_{1} - 7 x_{2} + 4 x_{3}=10`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 1 & 2 & 8 \\ -1 & -2 & 3 & 1 \\ 3 & -7 & 4 & 10\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 3 \\ 0 & 1 & 0 & 1 \\ 0 & 0 & 1 & 2\end{bmatrix}`$.

Operaciones: F2 ← F2 − (-1)F1; F3 ← F3 − (3)F1; F2 ← F2/(-1); F1 ← F1 − (1)F2; F3 ← F3 − (-10)F2; F3 ← F3/(-52); F1 ← F1 − (7)F3; F2 ← F2 − (-5)F3.

Rangos: r(A)=3, r([A|b])=3, incógnitas=3. **SCD**. Solución: $`\left( 3, \  1, \  2\right)`$. Se verifica sustituyendo en las ecuaciones originales.

**Inciso 13.**

- $`2 x_{1} + 2 x_{2} + 2 x_{3}=0`$; $`- 2 x_{1} + 5 x_{2} + 2 x_{3}=0`$; $`- 7 x_{1} + 7 x_{2} + x_{3}=0`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}2 & 2 & 2 & 0 \\ -2 & 5 & 2 & 0 \\ -7 & 7 & 1 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & \frac{3}{7} & 0 \\ 0 & 1 & \frac{4}{7} & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F1 ← F1/(2); F2 ← F2 − (-2)F1; F3 ← F3 − (-7)F1; F2 ← F2/(7); F1 ← F1 − (1)F2; F3 ← F3 − (14)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=3. **SCI**. Solución: $`\left( - \frac{3 x_{3}}{7}, \  - \frac{4 x_{3}}{7}, \  x_{3}\right)`$. Variables libres: x_3. Se verifica sustituyendo en las ecuaciones originales.

**Inciso 14.**

- $`x_{1} - x_{2} + 2 x_{3} - x_{4}=-1`$; $`2 x_{1} + x_{2} - 2 x_{3} - 2 x_{4}=-2`$; $`- x_{1} + 2 x_{2} - 4 x_{3} + x_{4}=1`$; $`3 x_{1} - 3 x_{4}=-3`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & -1 & 2 & -1 & -1 \\ 2 & 1 & -2 & -2 & -2 \\ -1 & 2 & -4 & 1 & 1 \\ 3 & 0 & 0 & -3 & -3\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & -1 & -1 \\ 0 & 1 & -2 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F2 ← F2 − (2)F1; F3 ← F3 − (-1)F1; F4 ← F4 − (3)F1; F2 ← F2/(3); F1 ← F1 − (-1)F2; F3 ← F3 − (1)F2; F4 ← F4 − (3)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=4. **SCI**. Solución: $`\left( x_{4} - 1, \  2 x_{3}, \  x_{3}, \  x_{4}\right)`$. Variables libres: x_3, x_4. Se verifica sustituyendo en las ecuaciones originales.

**Inciso 15.**

- $`2 x_{1} - 3 x_{2}=-2`$; $`2 x_{1} + x_{2}=1`$; $`3 x_{1} + 2 x_{2}=1`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}2 & -3 & -2 \\ 2 & 1 & 1 \\ 3 & 2 & 1\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}`$.

Operaciones: F1 ← F1/(2); F2 ← F2 − (2)F1; F3 ← F3 − (3)F1; F2 ← F2/(4); F1 ← F1 − (-3/2)F2; F3 ← F3 − (13/2)F2; F3 ← F3/(-7/8); F1 ← F1 − (1/8)F3; F2 ← F2 − (3/4)F3.

Rangos: r(A)=2, r([A|b])=3, incógnitas=2. Hay una fila contradictoria; **SI (sin solución)**.

**Inciso 16.**

- $`3 x_{1} + 2 x_{2} - x_{3}=-15`$; $`5 x_{1} + 3 x_{2} + 2 x_{3}=0`$; $`3 x_{1} + x_{2} + 3 x_{3}=11`$; $`11 x_{1} + 7 x_{2}=-30`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}3 & 2 & -1 & -15 \\ 5 & 3 & 2 & 0 \\ 3 & 1 & 3 & 11 \\ 11 & 7 & 0 & -30\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & -4 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 7 \\ 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F1 ← F1/(3); F2 ← F2 − (5)F1; F3 ← F3 − (3)F1; F4 ← F4 − (11)F1; F2 ← F2/(-1/3); F1 ← F1 − (2/3)F2; F3 ← F3 − (-1)F2; F4 ← F4 − (-1/3)F2; F3 ← F3/(-7); F1 ← F1 − (7)F3; F2 ← F2 − (-11)F3.

Rangos: r(A)=3, r([A|b])=3, incógnitas=3. **SCD**. Solución: $`\left( -4, \  2, \  7\right)`$. Se verifica sustituyendo en las ecuaciones originales.

**Inciso 17.**

- $`4 x_{1} - 8 x_{2}=12`$; $`3 x_{1} - 6 x_{2}=9`$; $`- 2 x_{1} + 4 x_{2}=-6`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}4 & -8 & 12 \\ 3 & -6 & 9 \\ -2 & 4 & -6\end{bmatrix}`$ → $`\begin{bmatrix}1 & -2 & 3 \\ 0 & 0 & 0 \\ 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F1 ← F1/(4); F2 ← F2 − (3)F1; F3 ← F3 − (-2)F1.

Rangos: r(A)=1, r([A|b])=1, incógnitas=2. **SCI**. Solución: $`\left( 2 x_{2} + 3, \  x_{2}\right)`$. Variables libres: x_2. Se verifica sustituyendo en las ecuaciones originales.

**Inciso 18.**

- $`5 x_{1} + 2 x_{2} + 6 x_{3}=0`$; $`- 2 x_{1} + x_{2} + 3 x_{3}=0`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}5 & 2 & 6 & 0 \\ -2 & 1 & 3 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 0 \\ 0 & 1 & 3 & 0\end{bmatrix}`$.

Operaciones: F1 ← F1/(5); F2 ← F2 − (-2)F1; F2 ← F2/(9/5); F1 ← F1 − (2/5)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=3. **SCI**. Solución: $`\left( 0, \  - 3 x_{3}, \  x_{3}\right)`$. Variables libres: x_3. Se verifica sustituyendo en las ecuaciones originales.

**Inciso 19.**

- $`x_{1} - 2 x_{2} + x_{3} - 4 x_{4}=1`$; $`x_{1} + 3 x_{2} + 7 x_{3} + 2 x_{4}=2`$; $`x_{1} - 12 x_{2} - 11 x_{3} - 16 x_{4}=5`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & -2 & 1 & -4 & 1 \\ 1 & 3 & 7 & 2 & 2 \\ 1 & -12 & -11 & -16 & 5\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & \frac{17}{5} & - \frac{8}{5} & 0 \\ 0 & 1 & \frac{6}{5} & \frac{6}{5} & 0 \\ 0 & 0 & 0 & 0 & 1\end{bmatrix}`$.

Operaciones: F2 ← F2 − (1)F1; F3 ← F3 − (1)F1; F2 ← F2/(5); F1 ← F1 − (-2)F2; F3 ← F3 − (-10)F2; F3 ← F3/(6); F1 ← F1 − (7/5)F3; F2 ← F2 − (1/5)F3.

Rangos: r(A)=2, r([A|b])=3, incógnitas=4. Hay una fila contradictoria; **SI (sin solución)**.

</details>

---

### Ejercicio 1.9

Modelar las seis situaciones de la guía con sistemas y resolver.

1. Cinco gaseosas y cuatro aguas cuestan 705 pesos; cuatro gaseosas y seis aguas, 760. Hallar los precios.
2. Hay 50 habitaciones simples o dobles y 87 camas. Determinar cuántas de cada tipo.
3. Corral de conejos y gallinas con 61 cabezas y 196 patas. Encontrar cantidades.
4. Sesenta camiones grandes/medianos/chicos cargan 15/10/5 toneladas y recorren 400/300/100 km por día. Total: 475 toneladas y 12500 km. Hallar cantidades.
5. Se pagan 156 pesos por 24 litros de vino, 6 kg de jamón y 12 litros de aceite. El aceite vale tres vinos; el jamón, cuatro aceites más cuatro vinos. Hallar precios unitarios.
6. Treinta personas: hombres+mujeres=2 niños; hombres+3 mujeres=2 niños+20. Encontrar cantidades.

<details>
<summary><b>Ver solución</b></summary>

**1. Precios de gaseosa y agua.** Las incógnitas respetan el orden del título.

- $`5 x_{1} + 4 x_{2}=705`$; $`4 x_{1} + 6 x_{2}=760`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}5 & 4 & 705 \\ 4 & 6 & 760\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 85 \\ 0 & 1 & 70\end{bmatrix}`$.

Operaciones: F1 ← F1/(5); F2 ← F2 − (4)F1; F2 ← F2/(14/5); F1 ← F1 − (4/5)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=2. **SCD**. Solución: $`\left( 85, \  70\right)`$. Se verifica sustituyendo en las ecuaciones originales.

**2. Habitaciones dobles y simples.** Las incógnitas respetan el orden del título.

- $`x_{1} + x_{2}=50`$; $`2 x_{1} + x_{2}=87`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 1 & 50 \\ 2 & 1 & 87\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 37 \\ 0 & 1 & 13\end{bmatrix}`$.

Operaciones: F2 ← F2 − (2)F1; F2 ← F2/(-1); F1 ← F1 − (1)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=2. **SCD**. Solución: $`\left( 37, \  13\right)`$. Se verifica sustituyendo en las ecuaciones originales.

**3. Conejos y gallinas.** Las incógnitas respetan el orden del título.

- $`x_{1} + x_{2}=61`$; $`4 x_{1} + 2 x_{2}=196`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 1 & 61 \\ 4 & 2 & 196\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 37 \\ 0 & 1 & 24\end{bmatrix}`$.

Operaciones: F2 ← F2 − (4)F1; F2 ← F2/(-2); F1 ← F1 − (1)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=2. **SCD**. Solución: $`\left( 37, \  24\right)`$. Se verifica sustituyendo en las ecuaciones originales.

**4. Camiones grandes, medianos, pequeños (carga en toneladas).** Las incógnitas respetan el orden del título.

- $`x_{1} + x_{2} + x_{3}=60`$; $`15 x_{1} + 10 x_{2} + 5 x_{3}=475`$; $`400 x_{1} + 300 x_{2} + 100 x_{3}=12500`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 1 & 1 & 60 \\ 15 & 10 & 5 & 475 \\ 400 & 300 & 100 & 12500\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 5 \\ 0 & 1 & 0 & 25 \\ 0 & 0 & 1 & 30\end{bmatrix}`$.

Operaciones: F2 ← F2 − (15)F1; F3 ← F3 − (400)F1; F2 ← F2/(-5); F1 ← F1 − (1)F2; F3 ← F3 − (-100)F2; F3 ← F3/(-100); F1 ← F1 − (-1)F3; F2 ← F2 − (2)F3.

Rangos: r(A)=3, r([A|b])=3, incógnitas=3. **SCD**. Solución: $`\left( 5, \  25, \  30\right)`$. Se verifica sustituyendo en las ecuaciones originales.

**5. Precio por litro de vino, kg de jamón y litro de aceite.** Las incógnitas respetan el orden del título.

- $`24 x_{1} + 6 x_{2} + 12 x_{3}=156`$; $`- 3 x_{1} + x_{3}=0`$; $`- 4 x_{1} + x_{2} - 4 x_{3}=0`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}24 & 6 & 12 & 156 \\ -3 & 0 & 1 & 0 \\ -4 & 1 & -4 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 1 \\ 0 & 1 & 0 & 16 \\ 0 & 0 & 1 & 3\end{bmatrix}`$.

Operaciones: F1 ← F1/(24); F2 ← F2 − (-3)F1; F3 ← F3 − (-4)F1; F2 ← F2/(3/4); F1 ← F1 − (1/4)F2; F3 ← F3 − (2)F2; F3 ← F3/(-26/3); F1 ← F1 − (-1/3)F3; F2 ← F2 − (10/3)F3.

Rangos: r(A)=3, r([A|b])=3, incógnitas=3. **SCD**. Solución: $`\left( 1, \  16, \  3\right)`$. Se verifica sustituyendo en las ecuaciones originales.

**6. Hombres, mujeres y niños.** Las incógnitas respetan el orden del título.

- $`x_{1} + x_{2} + x_{3}=30`$; $`x_{1} + x_{2} - 2 x_{3}=0`$; $`x_{1} + 3 x_{2} - 2 x_{3}=20`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 1 & 1 & 30 \\ 1 & 1 & -2 & 0 \\ 1 & 3 & -2 & 20\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 10 \\ 0 & 1 & 0 & 10 \\ 0 & 0 & 1 & 10\end{bmatrix}`$.

Operaciones: F2 ← F2 − (1)F1; F3 ← F3 − (1)F1; F2 ↔ F3; F2 ← F2/(2); F1 ← F1 − (1)F2; F3 ← F3/(-3); F1 ← F1 − (5/2)F3; F2 ← F2 − (-3/2)F3.

Rangos: r(A)=3, r([A|b])=3, incógnitas=3. **SCD**. Solución: $`\left( 10, \  10, \  10\right)`$. Se verifica sustituyendo en las ecuaciones originales.

</details>

---

### Ejercicio 1.10

Determinar si los cuatro sistemas homogéneos admiten soluciones no triviales sin resolverlos.

- **1.** $`x_{1} + 3 x_{2} + 5 x_{3} + x_{4}=0`$; $`4 x_{1} - 7 x_{2} - 3 x_{3} - x_{4}=0`$; $`3 x_{1} + 2 x_{2} + 7 x_{3} + 8 x_{4}=0`$
- **2.** $`x_{1} + 2 x_{2} + 3 x_{3}=0`$; $`x_{2} + 4 x_{3}=0`$; $`5 x_{3}=0`$
- **3.** $`a_{11} x_{1} + a_{12} x_{2} + a_{13} x_{3}=0`$; $`a_{21} x_{1} + a_{22} x_{2} + a_{23} x_{3}=0`$
- **4.** $`x_{1} + x_{2}=0`$; $`2 x_{1} + 2 x_{2}=0`$

<details>
<summary><b>Ver solución</b></summary>

1. Sí: 3 ecuaciones, 4 incógnitas. 2. No: triangular, diagonal (1,1,5) no nula. 3. Sí: 2 ecuaciones, 3 incógnitas. 4. Sí: la segunda fila es el doble de la primera; rango 1.

</details>

---

### Ejercicio 1.11

Resolver los cuatro sistemas homogéneos.

- **1.** $`2 x_{1} + x_{2} + 3 x_{3}=0`$; $`x_{1} + 2 x_{2}=0`$; $`x_{2} + x_{3}=0`$
- **2.** $`3 x_{1} + x_{2} + x_{3} + x_{4}=0`$; $`5 x_{1} - x_{2} + x_{3} - x_{4}=0`$
- **3.** $`2 x_{1} - 4 x_{2} + x_{3} + x_{4}=0`$; $`x_{1} - 5 x_{2} + 2 x_{3}=0`$; $`- 2 x_{2} - 2 x_{3} - x_{4}=0`$; $`x_{1} + 3 x_{2} + x_{4}=0`$; $`x_{1} - 2 x_{2} - x_{3} + x_{4}=0`$
- **4.** $`x_{1} + 6 x_{2} - 2 x_{3}=0`$; $`2 x_{1} - 4 x_{2} + x_{3}=0`$

<details>
<summary><b>Ver solución</b></summary>

**1.** - $`2 x_{1} + x_{2} + 3 x_{3}=0`$; $`x_{1} + 2 x_{2}=0`$; $`x_{2} + x_{3}=0`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}2 & 1 & 3 & 0 \\ 1 & 2 & 0 & 0 \\ 0 & 1 & 1 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0\end{bmatrix}`$.

Operaciones: F1 ← F1/(2); F2 ← F2 − (1)F1; F2 ← F2/(3/2); F1 ← F1 − (1/2)F2; F3 ← F3 − (1)F2; F3 ← F3/(2); F1 ← F1 − (2)F3; F2 ← F2 − (-1)F3.

Rangos: r(A)=3, r([A|b])=3, incógnitas=3. **SCD**. Solución: $`\left( 0, \  0, \  0\right)`$. Se verifica sustituyendo en las ecuaciones originales.

**2.** - $`3 x_{1} + x_{2} + x_{3} + x_{4}=0`$; $`5 x_{1} - x_{2} + x_{3} - x_{4}=0`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}3 & 1 & 1 & 1 & 0 \\ 5 & -1 & 1 & -1 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & \frac{1}{4} & 0 & 0 \\ 0 & 1 & \frac{1}{4} & 1 & 0\end{bmatrix}`$.

Operaciones: F1 ← F1/(3); F2 ← F2 − (5)F1; F2 ← F2/(-8/3); F1 ← F1 − (1/3)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=4. **SCI**. Solución: $`\left( - \frac{x_{3}}{4}, \  - \frac{x_{3}}{4} - x_{4}, \  x_{3}, \  x_{4}\right)`$. Variables libres: x_3, x_4. Se verifica sustituyendo en las ecuaciones originales.

**3.** - $`2 x_{1} - 4 x_{2} + x_{3} + x_{4}=0`$; $`x_{1} - 5 x_{2} + 2 x_{3}=0`$; $`- 2 x_{2} - 2 x_{3} - x_{4}=0`$; $`x_{1} + 3 x_{2} + x_{4}=0`$; $`x_{1} - 2 x_{2} - x_{3} + x_{4}=0`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}2 & -4 & 1 & 1 & 0 \\ 1 & -5 & 2 & 0 & 0 \\ 0 & -2 & -2 & -1 & 0 \\ 1 & 3 & 0 & 1 & 0 \\ 1 & -2 & -1 & 1 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F1 ← F1/(2); F2 ← F2 − (1)F1; F4 ← F4 − (1)F1; F5 ← F5 − (1)F1; F2 ← F2/(-3); F1 ← F1 − (-2)F2; F3 ← F3 − (-2)F2; F4 ← F4 − (5)F2; F3 ← F3/(-3); F1 ← F1 − (-1/2)F3; F2 ← F2 − (-1/2)F3; F4 ← F4 − (2)F3; F5 ← F5 − (-3/2)F3; F4 ← F4/(-7/9); F1 ← F1 − (17/18)F4; F2 ← F2 − (5/18)F4; F3 ← F3 − (2/9)F4; F5 ← F5 − (5/6)F4.

Rangos: r(A)=4, r([A|b])=4, incógnitas=4. **SCD**. Solución: $`\left( 0, \  0, \  0, \  0\right)`$. Se verifica sustituyendo en las ecuaciones originales.

**4.** - $`x_{1} + 6 x_{2} - 2 x_{3}=0`$; $`2 x_{1} - 4 x_{2} + x_{3}=0`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 6 & -2 & 0 \\ 2 & -4 & 1 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & - \frac{1}{8} & 0 \\ 0 & 1 & - \frac{5}{16} & 0\end{bmatrix}`$.

Operaciones: F2 ← F2 − (2)F1; F2 ← F2/(-16); F1 ← F1 − (6)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=3. **SCI**. Solución: $`\left( \frac{x_{3}}{8}, \  \frac{5 x_{3}}{16}, \  x_{3}\right)`$. Variables libres: x_3. Se verifica sustituyendo en las ecuaciones originales.

</details>

---

## Problemas avanzados

En los ejercicios con parámetros es indispensable tratar por separado los valores que anulan un pivote.

---

### Ejercicio 1.12

Si (5/2,−1,5/2) resuelve las ecuaciones dadas, hallar α y decidir unicidad.

Sistema: α variable; x+y−z=−1, −αx−(α+1)y+(α+2)z=8, −x−y+3z=6.

<details>
<summary><b>Ver solución</b></summary>

Sustituir en la segunda da α+6=8; α=2. **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 1 & -1 & -1 \\ -2 & -3 & 4 & 8 \\ -1 & -1 & 3 & 6\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & \frac{5}{2} \\ 0 & 1 & 0 & -1 \\ 0 & 0 & 1 & \frac{5}{2}\end{bmatrix}`$.

Operaciones: F2 ← F2 − (-2)F1; F3 ← F3 − (-1)F1; F2 ← F2/(-1); F1 ← F1 − (1)F2; F3 ← F3/(2); F1 ← F1 − (1)F3; F2 ← F2 − (-2)F3.

Rangos: r(A)=3, r([A|b])=3, incógnitas=3. **SCD**. Solución: $`\left( \frac{5}{2}, \  -1, \  \frac{5}{2}\right)`$. Se verifica sustituyendo en las ecuaciones originales.

</details>

---

### Ejercicio 1.13

Determinar k si (1,2,3) es solución y resolver después para k=2.

Sistema: 2kx−3y+z=7, −x+ky−3z=0, 9x+2y−2z=7.

<details>
<summary><b>Ver solución</b></summary>

La primera ecuación exige 2k−6+3=7, k=5. La segunda −1+2k−9=0 también k=5; la tercera 9+4−6=7. Para k=2: **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}4 & -3 & 1 & 7 \\ -1 & 2 & -3 & 0 \\ 9 & 2 & -2 & 7\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & \frac{21}{25} \\ 0 & 1 & 0 & - \frac{42}{25} \\ 0 & 0 & 1 & - \frac{7}{5}\end{bmatrix}`$.

Operaciones: F1 ← F1/(4); F2 ← F2 − (-1)F1; F3 ← F3 − (9)F1; F2 ← F2/(5/4); F1 ← F1 − (-3/4)F2; F3 ← F3 − (35/4)F2; F3 ← F3/(15); F1 ← F1 − (-7/5)F3; F2 ← F2 − (-11/5)F3.

Rangos: r(A)=3, r([A|b])=3, incógnitas=3. **SCD**. Solución: $`\left( \frac{21}{25}, \  - \frac{42}{25}, \  - \frac{7}{5}\right)`$. Se verifica sustituyendo en las ecuaciones originales.

</details>

---

### Ejercicio 1.14

Clasificar el sistema de la guía en función de k.

Sistema: −2x+3y+5z=2, 4x−2y−8z=2, 2x−y+kz=−1.

<details>
<summary><b>Ver solución</b></summary>

A=$`\begin{bmatrix}-2 & 3 & 5 \\ 4 & -2 & -8 \\ 2 & -1 & k\end{bmatrix}`$, b=$`\begin{bmatrix}2 \\ 2 \\ -1\end{bmatrix}`$. det(A)=$`- 8 \left(k + 4\right)`$. Si k≠−4, SCD. Si k=−4, la tercera fila de coeficientes es la mitad de la segunda pero el término independiente debería ser 1 y es −1: SI. No tiene caso SCI.

</details>

---

### Ejercicio 1.15

Clasificar el sistema de la guía según a.

Sistema: x+2y−3z=4, 3x−y+5z=2, 4x+y+(a²−14)z=a+2.

<details>
<summary><b>Ver solución</b></summary>

A=$`\begin{bmatrix}1 & 2 & -3 \\ 3 & -1 & 5 \\ 4 & 1 & a^{2} - 14\end{bmatrix}`$, b=$`\begin{bmatrix}4 \\ 2 \\ a + 2\end{bmatrix}`$. F₃−F₁−F₂ da (a²−16)z=a−4. Si a≠±4, SCD; a=−4, contradicción (SI); a=4, ecuación 0=0 y las dos primeras son LI (SCI).

</details>

---

### Ejercicio 1.16

Probar que una matriz 2×2 con ad−bc≠0 reduce a I₂ y que Ax=b es un SCD.

<details>
<summary><b>Ver solución</b></summary>

Si a≠0, F₂←F₂−(c/a)F₁ deja pivote (ad−bc)/a≠0; normalizando ambos pivotes y anulando arriba se obtiene I₂. Si a=0, −bc≠0, cambiamos filas y reducimos como antes. Las operaciones son invertibles; aplicadas a [A|b], dejan [I|d]. Por eso x=d es único.

</details>

---

### Ejercicio 1.17

¿Para qué λ el sistema homogéneo con matriz $`\begin{bmatrix}\lambda - 3 & 1 \\ 1 & \lambda - 3\end{bmatrix}`$ admite soluciones no nulas?

<details>
<summary><b>Ver solución</b></summary>

det=(λ−3)²−1=(λ−4)(λ−2). La nulidad del determinante equivale a rango menor que 2. **λ=2 o λ=4**; para los demás solo x=y=0.

</details>
