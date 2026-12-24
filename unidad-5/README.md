# Unidad 5 · Espacios vectoriales

[← Volver al índice](../README.md) · [Descargar en PDF](unidad-5.pdf)

Guía 2026, ejercicios 5.1–5.39.

> Material de estudio no oficial, elaborado con asistencia de IA. Las consignas se reformulan.

---

## Lo que hay que saber

Subespacio: contiene el cero y es cerrado por combinaciones lineales. Una base es LI y genera el espacio. Para una matriz con los vectores como columnas, elegí las columnas pivote de la matriz original. La dimensión del núcleo es n−rango.

---

## Espacios y subespacios



---

### Ejercicio 5.1

Dados u=(2, 0, -1, 3), v=(5, 4, 7, -1), w=(6, 2, 0, 9), realizar seis operaciones.

u−v, 7v+3w, −w+v, 3(u−7v), −3v−8w, 2v−(u+w).

<details>
<summary><b>Ver solución</b></summary>

**a.** u−v=(-3, -4, -8, 4)

**b.** 7v+3w=(53, 34, 49, 20)

**c.** −w+v=(-1, 2, 7, -10)

**d.** 3(u−7v)=(-99, -84, -150, 30)

**e.** −3v−8w=(-63, -28, -21, -69)

**f.** 2v−(u+w)=(2, 6, 15, -14)

</details>

---

### Ejercicio 5.2

Despejar x si 2u−v+x=7x+w.

<details>
<summary><b>Ver solución</b></summary>

6x=2u−v−w → x=(-7/6, -1, -3/2, -1/3).

</details>

---

### Ejercicio 5.3

Expresar (0,5,6,−3) en términos de (−1,3,2,0),(2,0,4,−1),(7,1,1,4),(6,3,1,2).

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}-1 & 2 & 7 & 6 & 0 \\ 3 & 0 & 1 & 3 & 5 \\ 2 & 4 & 1 & 1 & 6 \\ 0 & -1 & 4 & 2 & -3\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 0 & 1 \\ 0 & 1 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 & -1 \\ 0 & 0 & 0 & 1 & 1\end{bmatrix}`$.

Operaciones: F1 ← F1/(-1); F2 ← F2 − (3)F1; F3 ← F3 − (2)F1; F2 ← F2/(6); F1 ← F1 − (-2)F2; F3 ← F3 − (8)F2; F4 ← F4 − (-1)F2; F3 ← F3/(-43/3); F1 ← F1 − (1/3)F3; F2 ← F2 − (11/3)F3; F4 ← F4 − (23/3)F3; F4 ← F4/(-217/86); F1 ← F1 − (28/43)F4; F2 ← F2 − (-29/86)F4; F3 ← F3 − (45/43)F4.

Rangos: r(A)=4, r([A|b])=4, incógnitas=4. **SCD**. Solución: $`\left( 1, \  1, \  -1, \  1\right)`$. Se verifica sustituyendo en las ecuaciones originales.

</details>

---

### Ejercicio 5.4

Justificar que (1,0,1,0) no está generado por (1,0,−2,1),(2,0,1,2),(1,−2,2,3).

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 2 & 1 & 1 \\ 0 & 0 & -2 & 0 \\ -2 & 1 & 2 & 1 \\ 1 & 2 & 3 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}`$.

Operaciones: F3 ← F3 − (-2)F1; F4 ← F4 − (1)F1; F2 ↔ F3; F2 ← F2/(5); F1 ← F1 − (2)F2; F3 ← F3/(-2); F1 ← F1 − (-3/5)F3; F2 ← F2 − (4/5)F3; F4 ← F4 − (2)F3; F4 ← F4/(-1); F1 ← F1 − (-1/5)F4; F2 ← F2 − (3/5)F4.

Rangos: r(A)=3, r([A|b])=4, incógnitas=3. Hay una fila contradictoria; **SI (sin solución)**.

</details>

---

### Ejercicio 5.5

Decidir si los siete conjuntos con sus operaciones indicadas son espacios vectoriales.

1. ℝ³ con suma estándar y α(x,y,z)=(αx,y,z).
2. Pares con x≥0 y operaciones estándar.
3. n-tuplas (x,…,x) con operaciones estándar.
4. Pares con suma desplazada (x+x′+1,y+y′+1), producto escalar estándar.
5. Matrices [[a,1],[1,b]].
6. Matrices diagonales [[a,0],[0,b]].
7. Matrices [[a,a+b],[a+b,b]].

<details>
<summary><b>Ver solución</b></summary>

1. No: multiplicar por 0 a (1,1,1) da (0,1,1), distinto de 0. 2. No: (1,0) pertenece pero −(1,0) no. 3. Sí: span{(1,…,1)}. 4. No: el cero aditivo es (−1,−1), pero 0·v=(0,0). 5. No: matrices con fuera de diagonal 1 no contienen la nula. 6. Sí: matrices diagonales generadas por E₁₁,E₂₂. 7. Sí: se parametrizan linealmente por a,b como a[[1,1],[1,0]]+b[[0,1],[1,1]].

</details>

---

### Ejercicio 5.6

Subespacios de ℝ³: (a,0,0), (a,1,1), b=a+c y b=a+c+1.

<details>
<summary><b>Ver solución</b></summary>

1. Sí: generado por (1,0,0). 2. No: no contiene 0. 3. Sí: núcleo de a−b+c=0, generado por (1,1,0),(0,1,1). 4. No: el origen no satisface la ecuación.

</details>

---

### Ejercicio 5.7

Subespacios de M₂₂: entradas enteras, traza nula, determinante nulo.

<details>
<summary><b>Ver solución</b></summary>

1. No: E₁₁ pertenece pero 1/2E₁₁ no. 2. Sí: kernel de la traza, a+d=0. 3. No: diag(1,0) y diag(0,1) son singulares, su suma es I₂, no singular.

</details>

---

### Ejercicio 5.8

Decidir si (3,3,3),(4,2,6),(1,5,6),(0,0,0) son combinaciones de (1,−1,3),(2,4,0).

<details>
<summary><b>Ver solución</b></summary>

Matriz de columnas $`\begin{bmatrix}1 & 2 \\ -1 & 4 \\ 3 & 0\end{bmatrix}`$.

**1. Objetivo (3, 3, 3).** **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 2 & 3 \\ -1 & 4 & 3 \\ 3 & 0 & 3\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F2 ← F2 − (-1)F1; F3 ← F3 − (3)F1; F2 ← F2/(6); F1 ← F1 − (2)F2; F3 ← F3 − (-6)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=2. **SCD**. Solución: $`\left( 1, \  1\right)`$. Se verifica sustituyendo en las ecuaciones originales.

**2. Objetivo (4, 2, 6).** **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 2 & 4 \\ -1 & 4 & 2 \\ 3 & 0 & 6\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 2 \\ 0 & 1 & 1 \\ 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F2 ← F2 − (-1)F1; F3 ← F3 − (3)F1; F2 ← F2/(6); F1 ← F1 − (2)F2; F3 ← F3 − (-6)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=2. **SCD**. Solución: $`\left( 2, \  1\right)`$. Se verifica sustituyendo en las ecuaciones originales.

**3. Objetivo (1, 5, 6).** **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 2 & 1 \\ -1 & 4 & 5 \\ 3 & 0 & 6\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}`$.

Operaciones: F2 ← F2 − (-1)F1; F3 ← F3 − (3)F1; F2 ← F2/(6); F1 ← F1 − (2)F2; F3 ← F3 − (-6)F2; F3 ← F3/(9); F1 ← F1 − (-1)F3; F2 ← F2 − (1)F3.

Rangos: r(A)=2, r([A|b])=3, incógnitas=2. Hay una fila contradictoria; **SI (sin solución)**.

**4. Objetivo (0, 0, 0).** **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 2 & 0 \\ -1 & 4 & 0 \\ 3 & 0 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F2 ← F2 − (-1)F1; F3 ← F3 − (3)F1; F2 ← F2/(6); F1 ← F1 − (2)F2; F3 ← F3 − (-6)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=2. **SCD**. Solución: $`\left( 0, \  0\right)`$. Se verifica sustituyendo en las ecuaciones originales.

</details>

---

### Ejercicio 5.9

Expresar (5,9,5),(2,0,6),(0,0,0),(2,2,3) como combinación de (2,1,4),(1,−1,3),(3,2,5), si es posible.

<details>
<summary><b>Ver solución</b></summary>

Matriz de columnas $`\begin{bmatrix}2 & 1 & 3 \\ 1 & -1 & 2 \\ 4 & 3 & 5\end{bmatrix}`$.

**1. Objetivo (5, 9, 5).** **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}2 & 1 & 3 & 5 \\ 1 & -1 & 2 & 9 \\ 4 & 3 & 5 & 5\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 3 \\ 0 & 1 & 0 & -4 \\ 0 & 0 & 1 & 1\end{bmatrix}`$.

Operaciones: F1 ← F1/(2); F2 ← F2 − (1)F1; F3 ← F3 − (4)F1; F2 ← F2/(-3/2); F1 ← F1 − (1/2)F2; F3 ← F3 − (1)F2; F3 ← F3/(-2/3); F1 ← F1 − (5/3)F3; F2 ← F2 − (-1/3)F3.

Rangos: r(A)=3, r([A|b])=3, incógnitas=3. **SCD**. Solución: $`\left( 3, \  -4, \  1\right)`$. Se verifica sustituyendo en las ecuaciones originales.

**2. Objetivo (2, 0, 6).** **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}2 & 1 & 3 & 2 \\ 1 & -1 & 2 & 0 \\ 4 & 3 & 5 & 6\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 4 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & -2\end{bmatrix}`$.

Operaciones: F1 ← F1/(2); F2 ← F2 − (1)F1; F3 ← F3 − (4)F1; F2 ← F2/(-3/2); F1 ← F1 − (1/2)F2; F3 ← F3 − (1)F2; F3 ← F3/(-2/3); F1 ← F1 − (5/3)F3; F2 ← F2 − (-1/3)F3.

Rangos: r(A)=3, r([A|b])=3, incógnitas=3. **SCD**. Solución: $`\left( 4, \  0, \  -2\right)`$. Se verifica sustituyendo en las ecuaciones originales.

**3. Objetivo (0, 0, 0).** **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}2 & 1 & 3 & 0 \\ 1 & -1 & 2 & 0 \\ 4 & 3 & 5 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0\end{bmatrix}`$.

Operaciones: F1 ← F1/(2); F2 ← F2 − (1)F1; F3 ← F3 − (4)F1; F2 ← F2/(-3/2); F1 ← F1 − (1/2)F2; F3 ← F3 − (1)F2; F3 ← F3/(-2/3); F1 ← F1 − (5/3)F3; F2 ← F2 − (-1/3)F3.

Rangos: r(A)=3, r([A|b])=3, incógnitas=3. **SCD**. Solución: $`\left( 0, \  0, \  0\right)`$. Se verifica sustituyendo en las ecuaciones originales.

**4. Objetivo (2, 2, 3).** **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}2 & 1 & 3 & 2 \\ 1 & -1 & 2 & 2 \\ 4 & 3 & 5 & 3\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & \frac{1}{2} \\ 0 & 1 & 0 & - \frac{1}{2} \\ 0 & 0 & 1 & \frac{1}{2}\end{bmatrix}`$.

Operaciones: F1 ← F1/(2); F2 ← F2 − (1)F1; F3 ← F3 − (4)F1; F2 ← F2/(-3/2); F1 ← F1 − (1/2)F2; F3 ← F3 − (1)F2; F3 ← F3/(-2/3); F1 ← F1 − (5/3)F3; F2 ← F2 − (-1/3)F3.

Rangos: r(A)=3, r([A|b])=3, incógnitas=3. **SCD**. Solución: $`\left( \frac{1}{2}, \  - \frac{1}{2}, \  \frac{1}{2}\right)`$. Se verifica sustituyendo en las ecuaciones originales.

</details>

---

### Ejercicio 5.10

Estudiar combinaciones de A=[[1,2],[−1,3]], B=[[0,1],[2,4]], C=[[4,−2],[0,−2]].

Matrices objetivo: $`\begin{bmatrix}6 & 3 \\ 0 & 8\end{bmatrix}`$, $`\begin{bmatrix}-1 & 7 \\ 5 & 1\end{bmatrix}`$, $`\begin{bmatrix}0 & 0 \\ 0 & 0\end{bmatrix}`$, $`\begin{bmatrix}6 & -1 \\ -8 & -8\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

Identificamos matrices con vectores de ℝ⁴ leyendo por filas. Matriz de columnas $`\begin{bmatrix}1 & 0 & 4 \\ 2 & 1 & -2 \\ -1 & 2 & 0 \\ 3 & 4 & -2\end{bmatrix}`$.

**1. Objetivo (6, 3, 0, 8).** **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 0 & 4 & 6 \\ 2 & 1 & -2 & 3 \\ -1 & 2 & 0 & 0 \\ 3 & 4 & -2 & 8\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 2 \\ 0 & 1 & 0 & 1 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F2 ← F2 − (2)F1; F3 ← F3 − (-1)F1; F4 ← F4 − (3)F1; F3 ← F3 − (2)F2; F4 ← F4 − (4)F2; F3 ← F3/(24); F1 ← F1 − (4)F3; F2 ← F2 − (-10)F3; F4 ← F4 − (26)F3.

Rangos: r(A)=3, r([A|b])=3, incógnitas=3. **SCD**. Solución: $`\left( 2, \  1, \  1\right)`$. Se verifica sustituyendo en las ecuaciones originales.

**2. Objetivo (-1, 7, 5, 1).** **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 0 & 4 & -1 \\ 2 & 1 & -2 & 7 \\ -1 & 2 & 0 & 5 \\ 3 & 4 & -2 & 1\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}`$.

Operaciones: F2 ← F2 − (2)F1; F3 ← F3 − (-1)F1; F4 ← F4 − (3)F1; F3 ← F3 − (2)F2; F4 ← F4 − (4)F2; F3 ← F3/(24); F1 ← F1 − (4)F3; F2 ← F2 − (-10)F3; F4 ← F4 − (26)F3; F4 ← F4/(-101/6); F1 ← F1 − (4/3)F4; F2 ← F2 − (19/6)F4; F3 ← F3 − (-7/12)F4.

Rangos: r(A)=3, r([A|b])=4, incógnitas=3. Hay una fila contradictoria; **SI (sin solución)**.

**3. Objetivo (0, 0, 0, 0).** **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 0 & 4 & 0 \\ 2 & 1 & -2 & 0 \\ -1 & 2 & 0 & 0 \\ 3 & 4 & -2 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F2 ← F2 − (2)F1; F3 ← F3 − (-1)F1; F4 ← F4 − (3)F1; F3 ← F3 − (2)F2; F4 ← F4 − (4)F2; F3 ← F3/(24); F1 ← F1 − (4)F3; F2 ← F2 − (-10)F3; F4 ← F4 − (26)F3.

Rangos: r(A)=3, r([A|b])=3, incógnitas=3. **SCD**. Solución: $`\left( 0, \  0, \  0\right)`$. Se verifica sustituyendo en las ecuaciones originales.

**4. Objetivo (6, -1, -8, -8).** **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 0 & 4 & 6 \\ 2 & 1 & -2 & -1 \\ -1 & 2 & 0 & -8 \\ 3 & 4 & -2 & -8\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 2 \\ 0 & 1 & 0 & -3 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F2 ← F2 − (2)F1; F3 ← F3 − (-1)F1; F4 ← F4 − (3)F1; F3 ← F3 − (2)F2; F4 ← F4 − (4)F2; F3 ← F3/(24); F1 ← F1 − (4)F3; F2 ← F2 − (-10)F3; F4 ← F4 − (26)F3.

Rangos: r(A)=3, r([A|b])=3, incógnitas=3. **SCD**. Solución: $`\left( 2, \  -3, \  1\right)`$. Se verifica sustituyendo en las ecuaciones originales.

</details>

---

## Independencia lineal



---

### Ejercicio 5.11

Explicar por inspección la dependencia de los tres conjuntos.

1. (1,2),(−3,−6).
2. (1,2),(5,2),(0,5).
3. $`\begin{bmatrix}1 & 3 \\ 2 & 0\end{bmatrix}`$ y $`\begin{bmatrix}-1 & -3 \\ -2 & 0\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

1. (−3,−6)=−3(1,2). 2. Tres vectores en ℝ² superan la dimensión. 3. La segunda matriz es la opuesta de la primera.

</details>

---

### Ejercicio 5.12

Clasificar LI/LD los cuatro conjuntos de ℝ³.

- **1.** (2, -1, 4), (3, 6, 2), (2, 10, -4)
- **2.** (3, 1, 1), (2, -1, 5), (4, 0, -3)
- **3.** (6, 0, -1), (1, 1, 4)
- **4.** (1, 3, 3), (0, 1, 4), (5, 6, 3), (7, 2, -1)

<details>
<summary><b>Ver solución</b></summary>

**1.** $`\begin{bmatrix}2 & 3 & 2 \\ -1 & 6 & 10 \\ 4 & 2 & -4\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}`$. Rango=3, número de vectores=3. **LI**.

**2.** $`\begin{bmatrix}3 & 2 & 4 \\ 1 & -1 & 0 \\ 1 & 5 & -3\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}`$. Rango=3, número de vectores=3. **LI**.

**3.** $`\begin{bmatrix}6 & 1 \\ 0 & 1 \\ -1 & 4\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 \\ 0 & 1 \\ 0 & 0\end{bmatrix}`$. Rango=2, número de vectores=2. **LI**.

**4.** $`\begin{bmatrix}1 & 0 & 5 & 7 \\ 3 & 1 & 6 & 2 \\ 3 & 4 & 3 & -1\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & - \frac{17}{4} \\ 0 & 1 & 0 & \frac{5}{4} \\ 0 & 0 & 1 & \frac{9}{4}\end{bmatrix}`$. Rango=3, número de vectores=4. **LD**. Relación no trivial: coeficientes (17/4, -5/4, -9/4, 1).

</details>

---

### Ejercicio 5.13

Clasificar LI/LD los cuatro conjuntos de ℝ⁴.

- **1.** (1, 2, 1, -2), (0, -2, -2, 0), (0, 2, 3, 1), (3, 0, -3, 6)
- **2.** (4, -4, 8, 0), (2, 2, 4, 0), (6, 0, 0, 2), (6, 3, -3, 0)
- **3.** (4, 4, 0, 0), (0, 0, 6, 6), (-5, 0, 5, 5)
- **4.** (3, 0, 4, 1), (6, 2, -1, 2), (-3, 7, 8, 3)

<details>
<summary><b>Ver solución</b></summary>

**1.** $`\begin{bmatrix}1 & 0 & 0 & 3 \\ 2 & -2 & 2 & 0 \\ 1 & -2 & 3 & -3 \\ -2 & 0 & 1 & 6\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}`$. Rango=4, número de vectores=4. **LI**.

**2.** $`\begin{bmatrix}4 & 2 & 6 & 6 \\ -4 & 2 & 0 & 3 \\ 8 & 4 & 0 & -3 \\ 0 & 0 & 2 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}`$. Rango=4, número de vectores=4. **LI**.

**3.** $`\begin{bmatrix}4 & 0 & -5 \\ 4 & 0 & 0 \\ 0 & 6 & 5 \\ 0 & 6 & 5\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0\end{bmatrix}`$. Rango=3, número de vectores=3. **LI**.

**4.** $`\begin{bmatrix}3 & 6 & -3 \\ 0 & 2 & 7 \\ 4 & -1 & 8 \\ 1 & 2 & 3\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0\end{bmatrix}`$. Rango=3, número de vectores=3. **LI**.

</details>

---

### Ejercicio 5.14

Clasificar LI/LD los conjuntos A, B, C y D, vectorizando matrices por filas.

- **1.** (3, 1, 1), (2, -1, 5), (4, 0, -3)
- **2.** (4, -2, 0, 1), (-2, 1, 0, 1), (0, 0, 0, -2)
- **3.** (1, 2, 0, 3, 0, 0), (2, 0, 0, 4, 0, 0), (0, 1, 0, 0, 0, 0)
- **4.** (1, 1), (2, 2)

<details>
<summary><b>Ver solución</b></summary>

**1.** $`\begin{bmatrix}3 & 2 & 4 \\ 1 & -1 & 0 \\ 1 & 5 & -3\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}`$. Rango=3, número de vectores=3. **LI**.

**2.** $`\begin{bmatrix}4 & -2 & 0 \\ -2 & 1 & 0 \\ 0 & 0 & 0 \\ 1 & 1 & -2\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & - \frac{2}{3} \\ 0 & 1 & - \frac{4}{3} \\ 0 & 0 & 0 \\ 0 & 0 & 0\end{bmatrix}`$. Rango=2, número de vectores=3. **LD**. Relación no trivial: coeficientes (2/3, 4/3, 1).

**3.** $`\begin{bmatrix}1 & 2 & 0 \\ 2 & 0 & 1 \\ 0 & 0 & 0 \\ 3 & 4 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0\end{bmatrix}`$. Rango=3, número de vectores=3. **LI**.

**4.** $`\begin{bmatrix}1 & 2 \\ 1 & 2\end{bmatrix}`$ → $`\begin{bmatrix}1 & 2 \\ 0 & 0\end{bmatrix}`$. Rango=1, número de vectores=2. **LD**. Relación no trivial: coeficientes (-2, 1).

</details>

---

### Ejercicio 5.15

Decidir si los vectores están en un mismo plano que pasa por el origen.

- **1.** (1, 0, -2), (3, 1, 2), (1, -1, 0)
- **2.** (2, -1, 4), (4, 2, 3), (2, 7, -6)

<details>
<summary><b>Ver solución</b></summary>

**1.** Columnas generadoras: $`\begin{bmatrix}1 & 3 & 1 \\ 0 & 1 & -1 \\ -2 & 2 & 0\end{bmatrix}`$. Reducida: $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}`$. Pivotes en columnas 1, 2, 3; rango 3. Base: (1, 0, -2), (3, 1, 2), (1, -1, 0). Dimensión 3. Por tanto: **no**.

**2.** Columnas generadoras: $`\begin{bmatrix}2 & 4 & 2 \\ -1 & 2 & 7 \\ 4 & 3 & -6\end{bmatrix}`$. Reducida: $`\begin{bmatrix}1 & 0 & -3 \\ 0 & 1 & 2 \\ 0 & 0 & 0\end{bmatrix}`$. Pivotes en columnas 1, 2; rango 2. Base: (2, -1, 4), (4, 2, 3). Dimensión 2. Por tanto: **sí**.

</details>

---

### Ejercicio 5.16

Decidir si los vectores están en un mismo recta que pasa por el origen.

- **1.** (3, -6, 9), (2, -4, 6), (1, 1, 1)
- **2.** (2, -1, 4), (4, 2, 3), (2, 7, 6)
- **3.** (4, 6, 8), (2, 3, 4), (-2, -3, -4)

<details>
<summary><b>Ver solución</b></summary>

**1.** Columnas generadoras: $`\begin{bmatrix}3 & 2 & 1 \\ -6 & -4 & 1 \\ 9 & 6 & 1\end{bmatrix}`$. Reducida: $`\begin{bmatrix}1 & \frac{2}{3} & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0\end{bmatrix}`$. Pivotes en columnas 1, 3; rango 2. Base: (3, -6, 9), (1, 1, 1). Dimensión 2. Por tanto: **no**.

**2.** Columnas generadoras: $`\begin{bmatrix}2 & 4 & 2 \\ -1 & 2 & 7 \\ 4 & 3 & 6\end{bmatrix}`$. Reducida: $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}`$. Pivotes en columnas 1, 2, 3; rango 3. Base: (2, -1, 4), (4, 2, 3), (2, 7, 6). Dimensión 3. Por tanto: **no**.

**3.** Columnas generadoras: $`\begin{bmatrix}4 & 2 & -2 \\ 6 & 3 & -3 \\ 8 & 4 & -4\end{bmatrix}`$. Reducida: $`\begin{bmatrix}1 & \frac{1}{2} & - \frac{1}{2} \\ 0 & 0 & 0 \\ 0 & 0 & 0\end{bmatrix}`$. Pivotes en columnas 1; rango 1. Base: (4, 6, 8). Dimensión 1. Por tanto: **sí**.

</details>

---

### Ejercicio 5.17

Determinar α para que las columnas $`\begin{bmatrix}a & - \frac{1}{2} & - \frac{1}{2} \\ - \frac{1}{2} & a & - \frac{1}{2} \\ - \frac{1}{2} & \frac{1}{2} & a\end{bmatrix}`$ sean LD.

<details>
<summary><b>Ver solución</b></summary>

det A=$`\frac{a \left(2 a - 1\right) \left(2 a + 1\right)}{4}`$. Debe anularse; α=[-1/2, 0, 1/2].

</details>

---

### Ejercicio 5.18

¿(2,14,−3,7) pertenece a span{(1,4,−5,2),(1,2,3,1)}?

<details>
<summary><b>Ver solución</b></summary>

Matriz de columnas $`\begin{bmatrix}1 & 1 \\ 4 & 2 \\ -5 & 3 \\ 2 & 1\end{bmatrix}`$.

**1. Objetivo (2, 14, -3, 7).** **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 1 & 2 \\ 4 & 2 & 14 \\ -5 & 3 & -3 \\ 2 & 1 & 7\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F2 ← F2 − (4)F1; F3 ← F3 − (-5)F1; F4 ← F4 − (2)F1; F2 ← F2/(-2); F1 ← F1 − (1)F2; F3 ← F3 − (8)F2; F4 ← F4 − (-1)F2; F3 ← F3/(31); F1 ← F1 − (5)F3; F2 ← F2 − (-3)F3.

Rangos: r(A)=2, r([A|b])=3, incógnitas=2. Hay una fila contradictoria; **SI (sin solución)**.

</details>

---

### Ejercicio 5.19

Hallar α para que (3,α−3,2α) pertenezca a span{(2,0,4),(1,0,2)}.

<details>
<summary><b>Ver solución</b></summary>

El generado es la recta de (1,0,2), así la segunda coordenada debe ser 0 y la tercera el doble de la primera. α−3=0 y 2α=6: **α=3**.

</details>

---

## Base y dimensión



---

### Ejercicio 5.20

Explicar por dimensión por qué los cuatro conjuntos no son bases.

a) tres vectores (1,2),(0,3),(2,7) en ℝ²; b) dos vectores (−1,3,2),(6,1,1) en ℝ³; c) polinomios 1+x+x², x−1 en P₂; d) cinco matrices de M₂₂.

<details>
<summary><b>Ver solución</b></summary>

a) Tres vectores en ℝ²: LD. b) Dos vectores no generan ℝ³. c) Dos polinomios no generan P₂, dimensión 3. d) Cinco matrices de M₂₂, dimensión 4: LD.

</details>

---

### Ejercicio 5.21

Decidir cuáles de los conjuntos tienen rango completo y son bases.

- **1.** (2, 1), (3, 0)
- **2.** (4, 1), (-7, -8)
- **3.** (0, 0), (1, 3)
- **4.** (3, 9), (-4, -12)

<details>
<summary><b>Ver solución</b></summary>

**1.** $`\begin{bmatrix}2 & 3 \\ 1 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 \\ 0 & 1\end{bmatrix}`$. Rango=2, número de vectores=2. **LI**.

**2.** $`\begin{bmatrix}4 & -7 \\ 1 & -8\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 \\ 0 & 1\end{bmatrix}`$. Rango=2, número de vectores=2. **LI**.

**3.** $`\begin{bmatrix}0 & 1 \\ 0 & 3\end{bmatrix}`$ → $`\begin{bmatrix}0 & 1 \\ 0 & 0\end{bmatrix}`$. Rango=1, número de vectores=2. **LD**. Relación no trivial: coeficientes (1, 0).

**4.** $`\begin{bmatrix}3 & -4 \\ 9 & -12\end{bmatrix}`$ → $`\begin{bmatrix}1 & - \frac{4}{3} \\ 0 & 0\end{bmatrix}`$. Rango=1, número de vectores=2. **LD**. Relación no trivial: coeficientes (4/3, 1).

Como cada conjunto tiene exactamente la dimensión del espacio, LI equivale a ser base.

</details>

---

### Ejercicio 5.22

Decidir cuáles de los conjuntos tienen rango completo y son bases.

- **1.** (1, 0, 0), (2, 2, 0), (3, 3, 3)
- **2.** (3, 1, -4), (2, 5, 6), (1, 4, 8)
- **3.** (2, -3, 1), (4, 1, 1), (0, -7, 1)
- **4.** (1, 6, 4), (2, 4, -1), (-1, 2, 5)

<details>
<summary><b>Ver solución</b></summary>

**1.** $`\begin{bmatrix}1 & 2 & 3 \\ 0 & 2 & 3 \\ 0 & 0 & 3\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}`$. Rango=3, número de vectores=3. **LI**.

**2.** $`\begin{bmatrix}3 & 2 & 1 \\ 1 & 5 & 4 \\ -4 & 6 & 8\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}`$. Rango=3, número de vectores=3. **LI**.

**3.** $`\begin{bmatrix}2 & 4 & 0 \\ -3 & 1 & -7 \\ 1 & 1 & 1\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 2 \\ 0 & 1 & -1 \\ 0 & 0 & 0\end{bmatrix}`$. Rango=2, número de vectores=3. **LD**. Relación no trivial: coeficientes (-2, 1, 1).

**4.** $`\begin{bmatrix}1 & 2 & -1 \\ 6 & 4 & 2 \\ 4 & -1 & 5\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 1 \\ 0 & 1 & -1 \\ 0 & 0 & 0\end{bmatrix}`$. Rango=2, número de vectores=3. **LD**. Relación no trivial: coeficientes (-1, 1, 1).

Como cada conjunto tiene exactamente la dimensión del espacio, LI equivale a ser base.

</details>

---

### Ejercicio 5.23

Probar que las cuatro matrices de la guía forman base de M₂₂.

- **1.** $`\begin{bmatrix}3 & 6 \\ 3 & -6\end{bmatrix}`$
- **2.** $`\begin{bmatrix}0 & -1 \\ -1 & 0\end{bmatrix}`$
- **3.** $`\begin{bmatrix}0 & -8 \\ -12 & -4\end{bmatrix}`$
- **4.** $`\begin{bmatrix}1 & 0 \\ -1 & 2\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**1.** $`\begin{bmatrix}3 & 0 & 0 & 1 \\ 6 & -1 & -8 & 0 \\ 3 & -1 & -12 & -1 \\ -6 & 0 & -4 & 2\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}`$. Rango=4, número de vectores=4. **LI**. La dimensión es 4, así las cuatro LI generan M₂₂.

</details>

---

### Ejercicio 5.24

Base y dimensión de las soluciones de $`x_{1} + x_{2} - x_{3}=0`$; $`- 2 x_{1} - x_{2} + 2 x_{3}=0`$; $`- x_{1} + x_{3}=0`$.

<details>
<summary><b>Ver solución</b></summary>

Matriz $`\begin{bmatrix}1 & 1 & -1 \\ -2 & -1 & 2 \\ -1 & 0 & 1\end{bmatrix}`$; reducida $`\begin{bmatrix}1 & 0 & -1 \\ 0 & 1 & 0 \\ 0 & 0 & 0\end{bmatrix}`$. Rango=2, dim núcleo=1. Base: (1, 0, 1).

</details>

---

### Ejercicio 5.25

Base y dimensión de las soluciones de $`3 x_{1} + x_{2} + x_{3} + x_{4}=0`$; $`5 x_{1} - x_{2} + x_{3} - x_{4}=0`$.

<details>
<summary><b>Ver solución</b></summary>

Matriz $`\begin{bmatrix}3 & 1 & 1 & 1 \\ 5 & -1 & 1 & -1\end{bmatrix}`$; reducida $`\begin{bmatrix}1 & 0 & \frac{1}{4} & 0 \\ 0 & 1 & \frac{1}{4} & 1\end{bmatrix}`$. Rango=2, dim núcleo=2. Base: (-1/4, -1/4, 1, 0), (0, -1, 0, 1).

</details>

---

### Ejercicio 5.26

Base y dimensión de las soluciones de $`x_{1} - 4 x_{2} + 3 x_{3} - x_{4}=0`$; $`2 x_{1} - 8 x_{2} + 6 x_{3} - 2 x_{4}=0`$.

<details>
<summary><b>Ver solución</b></summary>

Matriz $`\begin{bmatrix}1 & -4 & 3 & -1 \\ 2 & -8 & 6 & -2\end{bmatrix}`$; reducida $`\begin{bmatrix}1 & -4 & 3 & -1 \\ 0 & 0 & 0 & 0\end{bmatrix}`$. Rango=1, dim núcleo=3. Base: (4, 1, 0, 0), (-3, 0, 1, 0), (1, 0, 0, 1).

</details>

---

### Ejercicio 5.27

Base y dimensión de las soluciones de $`x_{1} - 3 x_{2} + x_{3}=0`$; $`2 x_{1} - 6 x_{2} + 2 x_{3}=0`$; $`3 x_{1} - 9 x_{2} + 3 x_{3}=0`$.

<details>
<summary><b>Ver solución</b></summary>

Matriz $`\begin{bmatrix}1 & -3 & 1 \\ 2 & -6 & 2 \\ 3 & -9 & 3\end{bmatrix}`$; reducida $`\begin{bmatrix}1 & -3 & 1 \\ 0 & 0 & 0 \\ 0 & 0 & 0\end{bmatrix}`$. Rango=1, dim núcleo=2. Base: (3, 1, 0), (-1, 0, 1).

</details>

---

### Ejercicio 5.28

Base y dimensión de las soluciones de $`2 x_{1} + x_{2} + 3 x_{3}=0`$; $`x_{1} + 5 x_{3}=0`$; $`x_{2} + x_{3}=0`$.

<details>
<summary><b>Ver solución</b></summary>

Matriz $`\begin{bmatrix}2 & 1 & 3 \\ 1 & 0 & 5 \\ 0 & 1 & 1\end{bmatrix}`$; reducida $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}`$. Rango=3, dim núcleo=0. Base: ∅ (solo cero).

</details>

---

### Ejercicio 5.29

Base y dimensión de las soluciones de $`x_{1} + x_{2} + x_{3}=0`$; $`3 x_{1} + 2 x_{2} - 2 x_{3}=0`$; $`4 x_{1} + 3 x_{2} - x_{3}=0`$; $`6 x_{1} + 5 x_{2} + x_{3}=0`$.

<details>
<summary><b>Ver solución</b></summary>

Matriz $`\begin{bmatrix}1 & 1 & 1 \\ 3 & 2 & -2 \\ 4 & 3 & -1 \\ 6 & 5 & 1\end{bmatrix}`$; reducida $`\begin{bmatrix}1 & 0 & -4 \\ 0 & 1 & 5 \\ 0 & 0 & 0 \\ 0 & 0 & 0\end{bmatrix}`$. Rango=2, dim núcleo=1. Base: (4, -5, 1).

</details>

---

### Ejercicio 5.30

Base de los cuatro subespacios geométricos.

a) 3x−2y+5z=0; b) x−y=0; c) (2t,−t,4t); d) b=a+c.

<details>
<summary><b>Ver solución</b></summary>

a) Matriz $`\begin{bmatrix}3 & -2 & 5\end{bmatrix}`$; reducida $`\begin{bmatrix}1 & - \frac{2}{3} & \frac{5}{3}\end{bmatrix}`$. Rango=1, dim núcleo=2. Base: (2/3, 1, 0), (-5/3, 0, 1).

b) Matriz $`\begin{bmatrix}1 & -1 & 0\end{bmatrix}`$; reducida $`\begin{bmatrix}1 & -1 & 0\end{bmatrix}`$. Rango=1, dim núcleo=2. Base: (1, 1, 0), (0, 0, 1).

c) {(2,−1,4)} (dirección de la recta).

d) Matriz $`\begin{bmatrix}1 & -1 & 1\end{bmatrix}`$; reducida $`\begin{bmatrix}1 & -1 & 1\end{bmatrix}`$. Rango=1, dim núcleo=2. Base: (1, 1, 0), (-1, 0, 1).

</details>

---

### Ejercicio 5.31

Dimensión de (a,b,c,0); (a,b,a−b,a+b); (a,a,a,a).

<details>
<summary><b>Ver solución</b></summary>

a) 3, base e₁,e₂,e₃. b) 2, base {(1,0,1,1),(0,1,−1,1)}. c) 1, base {(1,1,1,1)}.

</details>

---

### Ejercicio 5.32

Si v₁,v₂,v₃ es base, probar que v₁, v₁+v₂, v₁+v₂+v₃ también lo es.

<details>
<summary><b>Ver solución</b></summary>

La matriz de coordenadas de los nuevos vectores en la base anterior es triangular superior con diagonal (1,1,1), determinante 1. Por tanto es invertible, los nuevos vectores son LI y generan V.

</details>

---

### Ejercicio 5.33

Hallar bases para los espacios de filas y columnas y verificar el rango.

- **1.** $`\begin{bmatrix}1 & -3 \\ 2 & -6\end{bmatrix}`$
- **2.** $`\begin{bmatrix}1 & 2 & -1 \\ 2 & 4 & 6 \\ 0 & 0 & -8\end{bmatrix}`$
- **3.** $`\begin{bmatrix}1 & 1 & 2 & 1 \\ 1 & 0 & 1 & 2 \\ 2 & 1 & 3 & 4\end{bmatrix}`$
- **4.** $`\begin{bmatrix}1 & -3 & 2 & 2 & 1 \\ 0 & 3 & 6 & 0 & -2 \\ 2 & -3 & -2 & 4 & 4 \\ 3 & -3 & 6 & 6 & 3 \\ 5 & -3 & 10 & 10 & 5\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**1.** A=$`\begin{bmatrix}1 & -3 \\ 2 & -6\end{bmatrix}`$; RREF=$`\begin{bmatrix}1 & -3 \\ 0 & 0\end{bmatrix}`$. Base de filas: (1, -3). Base de columnas (de A): (1, 2). Rango=1.

**2.** A=$`\begin{bmatrix}1 & 2 & -1 \\ 2 & 4 & 6 \\ 0 & 0 & -8\end{bmatrix}`$; RREF=$`\begin{bmatrix}1 & 2 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0\end{bmatrix}`$. Base de filas: (1, 2, -1), (0, 0, 8). Base de columnas (de A): (1, 2, 0), (-1, 6, -8). Rango=2.

**3.** A=$`\begin{bmatrix}1 & 1 & 2 & 1 \\ 1 & 0 & 1 & 2 \\ 2 & 1 & 3 & 4\end{bmatrix}`$; RREF=$`\begin{bmatrix}1 & 0 & 1 & 0 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}`$. Base de filas: (1, 1, 2, 1), (0, -1, -1, 1), (0, 0, 0, -1). Base de columnas (de A): (1, 1, 2), (1, 0, 1), (1, 2, 4). Rango=3.

**4.** A=$`\begin{bmatrix}1 & -3 & 2 & 2 & 1 \\ 0 & 3 & 6 & 0 & -2 \\ 2 & -3 & -2 & 4 & 4 \\ 3 & -3 & 6 & 6 & 3 \\ 5 & -3 & 10 & 10 & 5\end{bmatrix}`$; RREF=$`\begin{bmatrix}1 & 0 & 0 & 2 & \frac{5}{3} \\ 0 & 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 & - \frac{1}{3} \\ 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0\end{bmatrix}`$. Base de filas: (1, -3, 2, 2, 1), (0, 3, 6, 0, -2), (0, 0, -36, 0, 12). Base de columnas (de A): (1, 0, 2, 3, 5), (-3, 3, -3, -3, -3), (2, 6, -2, 6, 10). Rango=3.

</details>

---

### Ejercicio 5.34

Obtener bases de los tres conjuntos generadores.

- **1.** (1, 1, -4, -3), (2, 0, 2, -2), (2, -1, 3, 2)
- **2.** (-1, 1, -2, 0), (3, 3, 6, 0), (9, 0, 0, 3)
- **3.** (1, 1, 0, 0), (0, 0, 1, 1), (-2, 0, 2, 2), (0, -3, 0, 3)

<details>
<summary><b>Ver solución</b></summary>

**1.** Columnas generadoras: $`\begin{bmatrix}1 & 2 & 2 \\ 1 & 0 & -1 \\ -4 & 2 & 3 \\ -3 & -2 & 2\end{bmatrix}`$. Reducida: $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0\end{bmatrix}`$. Pivotes en columnas 1, 2, 3; rango 3. Base: (1, 1, -4, -3), (2, 0, 2, -2), (2, -1, 3, 2). Dimensión 3.

**2.** Columnas generadoras: $`\begin{bmatrix}-1 & 3 & 9 \\ 1 & 3 & 0 \\ -2 & 6 & 0 \\ 0 & 0 & 3\end{bmatrix}`$. Reducida: $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0\end{bmatrix}`$. Pivotes en columnas 1, 2, 3; rango 3. Base: (-1, 1, -2, 0), (3, 3, 6, 0), (9, 0, 0, 3). Dimensión 3.

**3.** Columnas generadoras: $`\begin{bmatrix}1 & 0 & -2 & 0 \\ 1 & 0 & 0 & -3 \\ 0 & 1 & 2 & 0 \\ 0 & 1 & 2 & 3\end{bmatrix}`$. Reducida: $`\begin{bmatrix}1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}`$. Pivotes en columnas 1, 2, 3, 4; rango 4. Base: (1, 1, 0, 0), (0, 0, 1, 1), (-2, 0, 2, 2), (0, -3, 0, 3). Dimensión 4.

</details>

---

### Ejercicio 5.35

Hallar bases para los espacios de filas y columnas y verificar el rango.

- **1.** $`\begin{bmatrix}2 & 0 & 2 & 2 \\ 3 & -4 & -1 & -9 \\ 1 & 2 & 3 & 7 \\ -3 & 1 & -2 & 0\end{bmatrix}`$
- **2.** $`\begin{bmatrix}2 & 3 & 5 & 7 & 4 \\ -1 & 2 & 1 & 0 & -2 \\ 4 & 1 & 5 & 9 & 8\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**1.** A=$`\begin{bmatrix}2 & 0 & 2 & 2 \\ 3 & -4 & -1 & -9 \\ 1 & 2 & 3 & 7 \\ -3 & 1 & -2 & 0\end{bmatrix}`$; RREF=$`\begin{bmatrix}1 & 0 & 1 & 1 \\ 0 & 1 & 1 & 3 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$. Base de filas: (2, 0, 2, 2), (0, -8, -8, -24). Base de columnas (de A): (2, 3, 1, -3), (0, -4, 2, 1). Rango=2.

**2.** A=$`\begin{bmatrix}2 & 3 & 5 & 7 & 4 \\ -1 & 2 & 1 & 0 & -2 \\ 4 & 1 & 5 & 9 & 8\end{bmatrix}`$; RREF=$`\begin{bmatrix}1 & 0 & 1 & 2 & 2 \\ 0 & 1 & 1 & 1 & 0 \\ 0 & 0 & 0 & 0 & 0\end{bmatrix}`$. Base de filas: (2, 3, 5, 7, 4), (0, 7, 7, 7, 0). Base de columnas (de A): (2, -1, 4), (3, 2, 1). Rango=2.

</details>

---

### Ejercicio 5.36

Elegir generadores LI y expresar los descartados como combinación de la base.

- **1.** (1, -1, 5, 2), (-2, 3, 1, 0), (4, -5, 9, 4), (0, 4, 2, -3), (-7, 18, 2, -8)
- **2.** (1, 0, 1, 1), (-3, 3, 7, 1), (-1, 3, 9, 3), (-5, 3, 5, -1)

<details>
<summary><b>Ver solución</b></summary>

**1.** Columnas generadoras: $`\begin{bmatrix}1 & -2 & 4 & 0 & -7 \\ -1 & 3 & -5 & 4 & 18 \\ 5 & 1 & 9 & 2 & 2 \\ 2 & 0 & 4 & -3 & -8\end{bmatrix}`$. Reducida: $`\begin{bmatrix}1 & 0 & 2 & 0 & -1 \\ 0 & 1 & -1 & 0 & 3 \\ 0 & 0 & 0 & 1 & 2 \\ 0 & 0 & 0 & 0 & 0\end{bmatrix}`$. Pivotes en columnas 1, 2, 4; rango 3. Base: (1, -1, 5, 2), (-2, 3, 1, 0), (0, 4, 2, -3). Dimensión 3.

Vector v3: coeficientes (2, -1, 0) en la base seleccionada.

Vector v5: coeficientes (-1, 3, 2) en la base seleccionada.

**2.** Columnas generadoras: $`\begin{bmatrix}1 & -3 & -1 & -5 \\ 0 & 3 & 3 & 3 \\ 1 & 7 & 9 & 5 \\ 1 & 1 & 3 & -1\end{bmatrix}`$. Reducida: $`\begin{bmatrix}1 & 0 & 2 & -2 \\ 0 & 1 & 1 & 1 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$. Pivotes en columnas 1, 2; rango 2. Base: (1, 0, 1, 1), (-3, 3, 7, 1). Dimensión 2.

Vector v3: coeficientes (2, 1) en la base seleccionada.

Vector v4: coeficientes (-2, 1) en la base seleccionada.

</details>

---

### Ejercicio 5.37

Hallar bases para los espacios de filas y columnas y verificar el rango.

- **1.** $`\begin{bmatrix}1 & -2 & -4 & 3 \\ -3 & 6 & 12 & -9 \\ 1 & 0 & 1 & 3\end{bmatrix}`$
- **2.** $`\begin{bmatrix}2 & -4 & 6 & 8 \\ 2 & -1 & 3 & -5 \\ 4 & -5 & 9 & 3 \\ 0 & 1 & -1 & -2\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**1.** A=$`\begin{bmatrix}1 & -2 & -4 & 3 \\ -3 & 6 & 12 & -9 \\ 1 & 0 & 1 & 3\end{bmatrix}`$; RREF=$`\begin{bmatrix}1 & 0 & 1 & 3 \\ 0 & 1 & \frac{5}{2} & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$. Base de filas: (1, -2, -4, 3), (0, 2, 5, 0). Base de columnas (de A): (1, -3, 1), (-2, 6, 0). Rango=2.

**2.** A=$`\begin{bmatrix}2 & -4 & 6 & 8 \\ 2 & -1 & 3 & -5 \\ 4 & -5 & 9 & 3 \\ 0 & 1 & -1 & -2\end{bmatrix}`$; RREF=$`\begin{bmatrix}1 & 0 & 1 & 0 \\ 0 & 1 & -1 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0\end{bmatrix}`$. Base de filas: (2, -4, 6, 8), (0, 6, -6, -26), (0, 0, 0, 14). Base de columnas (de A): (2, 2, 4, 0), (-4, -1, -5, 1), (8, -5, 3, -2). Rango=3.

</details>

---

### Ejercicio 5.38

Comprobar si b pertenece al espacio columna de cada A y hallar coeficientes.

- $`\begin{bmatrix}1 & 3 \\ 4 & -6\end{bmatrix}`$; b=(-2, 10)
- $`\begin{bmatrix}1 & -4 \\ 2 & -8\end{bmatrix}`$; b=(0, 1)
- $`\begin{bmatrix}1 & -1 & 1 \\ 1 & 1 & -1 \\ -1 & -1 & 1\end{bmatrix}`$; b=(2, 0, 0)

<details>
<summary><b>Ver solución</b></summary>

**1.** - $`x_{1} + 3 x_{2}=-2`$; $`4 x_{1} - 6 x_{2}=10`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 3 & -2 \\ 4 & -6 & 10\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 1 \\ 0 & 1 & -1\end{bmatrix}`$.

Operaciones: F2 ← F2 − (4)F1; F2 ← F2/(-18); F1 ← F1 − (3)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=2. **SCD**. Solución: $`\left( 1, \  -1\right)`$. Se verifica sustituyendo en las ecuaciones originales.

**2.** - $`x_{1} - 4 x_{2}=0`$; $`2 x_{1} - 8 x_{2}=1`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & -4 & 0 \\ 2 & -8 & 1\end{bmatrix}`$ → $`\begin{bmatrix}1 & -4 & 0 \\ 0 & 0 & 1\end{bmatrix}`$.

Operaciones: F2 ← F2 − (2)F1.

Rangos: r(A)=1, r([A|b])=2, incógnitas=2. Hay una fila contradictoria; **SI (sin solución)**.

**3.** - $`x_{1} - x_{2} + x_{3}=2`$; $`x_{1} + x_{2} - x_{3}=0`$; $`- x_{1} - x_{2} + x_{3}=0`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & -1 & 1 & 2 \\ 1 & 1 & -1 & 0 \\ -1 & -1 & 1 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 1 \\ 0 & 1 & -1 & -1 \\ 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F2 ← F2 − (1)F1; F3 ← F3 − (-1)F1; F2 ← F2/(2); F1 ← F1 − (-1)F2; F3 ← F3 − (-2)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=3. **SCI**. Solución: $`\left( 1, \  x_{3} - 1, \  x_{3}\right)`$. Variables libres: x_3. Se verifica sustituyendo en las ecuaciones originales.

</details>

---

### Ejercicio 5.39

Probar la dependencia de columnas en matrices 3×5 y de filas en matrices 5×3.

<details>
<summary><b>Ver solución</b></summary>

a) Cinco vectores en ℝ³: máximo 3 LI. b) Cinco vectores fila en ℝ³: máximo 3 LI. También rango≤3 en ambos casos.

</details>
