# Unidad 2 · Matrices

[← Volver al índice](../README.md) · [Descargar en PDF](unidad-2.pdf)

Guía de problemas 2026, ejercicios 2.1–2.12.

> Material de estudio no oficial, elaborado con asistencia de IA. Las consignas se reformulan.

---

## Lo que hay que saber

El producto AB está definido cuando columnas de A = filas de B. Las matrices se suman solo si tienen igual tamaño. En general AB≠BA. La inversa se obtiene reduciendo [A|I].

---

## Problemas básicos



---

### Ejercicio 2.1

A,B de 4×5, C de 5×2, D de 4×2, E de 5×4: determinar tamaños de las operaciones.

BA, AC+D, AE+B, AB+B, E(A+B), E(AC).

<details>
<summary><b>Ver solución</b></summary>

1. BA: no (5≠4). 2. AC+D: sí, 4×2. 3. AE+B: no, AE es 4×4. 4. AB+B: no, AB indefinido. 5. E(A+B): sí, 5×5. 6. E(AC): sí, 5×2.

</details>

---

### Ejercicio 2.2

A=$`\begin{bmatrix}3 & 0 \\ -1 & 2 \\ 1 & 1\end{bmatrix}`$, B=$`\begin{bmatrix}4 & -1 \\ 0 & 2\end{bmatrix}`$, C=$`\begin{bmatrix}1 & 4 & 2 \\ 3 & 1 & 5\end{bmatrix}`$, D=$`\begin{bmatrix}1 & 5 & 2 \\ -1 & 0 & 1 \\ 3 & 2 & 4\end{bmatrix}`$, E=$`\begin{bmatrix}6 & 1 & 3 \\ -1 & 1 & 2 \\ 4 & 1 & 3\end{bmatrix}`$. Realizar las seis operaciones pedidas.

AB, D+E, D−E, DE, ED, −7B.

<details>
<summary><b>Ver solución</b></summary>

En el producto, cada entrada es el producto escalar de una fila por una columna. Por ejemplo (AB)₁₁=3·4+0·0=12.

**1. AB =** $`\begin{bmatrix}12 & -3 \\ -4 & 5 \\ 4 & 1\end{bmatrix}`$

**2. D+E =** $`\begin{bmatrix}7 & 6 & 5 \\ -2 & 1 & 3 \\ 7 & 3 & 7\end{bmatrix}`$

**3. D−E =** $`\begin{bmatrix}-5 & 4 & -1 \\ 0 & -1 & -1 \\ -1 & 1 & 1\end{bmatrix}`$

**4. DE =** $`\begin{bmatrix}9 & 8 & 19 \\ -2 & 0 & 0 \\ 32 & 9 & 25\end{bmatrix}`$

**5. ED =** $`\begin{bmatrix}14 & 36 & 25 \\ 4 & -1 & 7 \\ 12 & 26 & 21\end{bmatrix}`$

**6. −7B =** $`\begin{bmatrix}-28 & 7 \\ 0 & -14\end{bmatrix}`$

</details>

---

### Ejercicio 2.3

Con las mismas matrices, evaluar las expresiones avanzadas.

a) 3C−D; b) (3E)D; c) (AB)C; d) A(BC); e) (4B)C+2B; f) D+E².

<details>
<summary><b>Ver solución</b></summary>

a) 3C−D indefinida (2×3 vs 3×3).

 b) (3E)D=$`\begin{bmatrix}42 & 108 & 75 \\ 12 & -3 & 21 \\ 36 & 78 & 63\end{bmatrix}`$.

 c) (AB)C=$`\begin{bmatrix}3 & 45 & 9 \\ 11 & -11 & 17 \\ 7 & 17 & 13\end{bmatrix}`$.

 d) A(BC)=$`\begin{bmatrix}3 & 45 & 9 \\ 11 & -11 & 17 \\ 7 & 17 & 13\end{bmatrix}`$, coincide por asociatividad.

 e) (4B)C+2B indefinida (2×3 vs 2×2).

 f) D+E²=$`\begin{bmatrix}48 & 15 & 31 \\ 0 & 2 & 6 \\ 38 & 10 & 27\end{bmatrix}`$.

</details>

---

### Ejercicio 2.4

Con A=$`\begin{bmatrix}3 & -2 & 7 \\ 6 & 5 & 4 \\ 0 & 4 & 9\end{bmatrix}`$ y B=$`\begin{bmatrix}6 & -2 & 4 \\ 0 & 1 & 3 \\ 7 & 7 & 5\end{bmatrix}`$, calcular solamente las filas/columnas señaladas.

a) fila 1 de AB; b) fila 3 de AB; c) columna 2 de AB; d) columna 1 de BA; e) fila 3 de AA; f) columna 3 de AA.

<details>
<summary><b>Ver solución</b></summary>

Multiplicar solo la fila izquierda o la columna derecha correspondiente.

**a. Fila 1 AB:** $`\begin{bmatrix}67 & 41 & 41\end{bmatrix}`$

**b. Fila 3 AB:** $`\begin{bmatrix}63 & 67 & 57\end{bmatrix}`$

**c. Columna 2 AB:** $`\begin{bmatrix}41 \\ 21 \\ 67\end{bmatrix}`$

**d. Columna 1 BA:** $`\begin{bmatrix}6 \\ 6 \\ 63\end{bmatrix}`$

**e. Fila 3 AA:** $`\begin{bmatrix}24 & 56 & 97\end{bmatrix}`$

**f. Columna 3 AA:** $`\begin{bmatrix}76 \\ 98 \\ 97\end{bmatrix}`$

</details>

---

### Ejercicio 2.5

Encontrar las inversas de A=$`\begin{bmatrix}1 & 2 \\ 2 & 5\end{bmatrix}`$, B=$`\begin{bmatrix}1 & 2 \\ 2 & a\end{bmatrix}`$, C=$`\begin{bmatrix}1 & 2 & 3 \\ 2 & 5 & 7 \\ -2 & -4 & -5\end{bmatrix}`$ y D=$`\begin{bmatrix}1 & 3 & -5 & 7 \\ 0 & 1 & 2 & -3 \\ 0 & 0 & 1 & 2 \\ 0 & 0 & 0 & 1\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

**A.** Determinante: 1. Reducimos $`\begin{bmatrix}1 & 2 & 1 & 0 \\ 2 & 5 & 0 & 1\end{bmatrix}`$ por F2 ← F2 − (2)F1; F1 ← F1 − (2)F2. Obtenemos $`\begin{bmatrix}1 & 0 & 5 & -2 \\ 0 & 1 & -2 & 1\end{bmatrix}`$. **Inversa:** $`\begin{bmatrix}5 & -2 \\ -2 & 1\end{bmatrix}`$. Se verifica AA⁻¹=I.

**B.** det=a−4. Si a≠4, B⁻¹=$`\begin{bmatrix}\frac{a}{a - 4} & - \frac{2}{a - 4} \\ - \frac{2}{a - 4} & \frac{1}{a - 4}\end{bmatrix}`$; si a=4, singular.

**C.** Determinante: 1. Reducimos $`\begin{bmatrix}1 & 2 & 3 & 1 & 0 & 0 \\ 2 & 5 & 7 & 0 & 1 & 0 \\ -2 & -4 & -5 & 0 & 0 & 1\end{bmatrix}`$ por F2 ← F2 − (2)F1; F3 ← F3 − (-2)F1; F1 ← F1 − (2)F2; F1 ← F1 − (1)F3; F2 ← F2 − (1)F3. Obtenemos $`\begin{bmatrix}1 & 0 & 0 & 3 & -2 & -1 \\ 0 & 1 & 0 & -4 & 1 & -1 \\ 0 & 0 & 1 & 2 & 0 & 1\end{bmatrix}`$. **Inversa:** $`\begin{bmatrix}3 & -2 & -1 \\ -4 & 1 & -1 \\ 2 & 0 & 1\end{bmatrix}`$. Se verifica AA⁻¹=I.

**D.** Determinante: 1. Reducimos $`\begin{bmatrix}1 & 3 & -5 & 7 & 1 & 0 & 0 & 0 \\ 0 & 1 & 2 & -3 & 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 2 & 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 & 0 & 0 & 0 & 1\end{bmatrix}`$ por F1 ← F1 − (3)F2; F1 ← F1 − (-11)F3; F2 ← F2 − (2)F3; F1 ← F1 − (38)F4; F2 ← F2 − (-7)F4; F3 ← F3 − (2)F4. Obtenemos $`\begin{bmatrix}1 & 0 & 0 & 0 & 1 & -3 & 11 & -38 \\ 0 & 1 & 0 & 0 & 0 & 1 & -2 & 7 \\ 0 & 0 & 1 & 0 & 0 & 0 & 1 & -2 \\ 0 & 0 & 0 & 1 & 0 & 0 & 0 & 1\end{bmatrix}`$. **Inversa:** $`\begin{bmatrix}1 & -3 & 11 & -38 \\ 0 & 1 & -2 & 7 \\ 0 & 0 & 1 & -2 \\ 0 & 0 & 0 & 1\end{bmatrix}`$. Se verifica AA⁻¹=I.

</details>

---

## Problemas avanzados



---

### Ejercicio 2.6

Resolver $`\begin{bmatrix}a - b & b + c \\ c + 3 d & 2 a - 4 d\end{bmatrix}`$=$`\begin{bmatrix}8 & 1 \\ 7 & 6\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

Igualar entrada por entrada en el orden a,b,c,d. **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & -1 & 0 & 0 & 8 \\ 0 & 1 & 1 & 0 & 1 \\ 0 & 0 & 1 & 3 & 7 \\ 2 & 0 & 0 & -4 & 6\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 0 & 5 \\ 0 & 1 & 0 & 0 & -3 \\ 0 & 0 & 1 & 0 & 4 \\ 0 & 0 & 0 & 1 & 1\end{bmatrix}`$.

Operaciones: F4 ← F4 − (2)F1; F1 ← F1 − (-1)F2; F4 ← F4 − (2)F2; F1 ← F1 − (1)F3; F2 ← F2 − (1)F3; F4 ← F4 − (-2)F3; F4 ← F4/(2); F1 ← F1 − (-3)F4; F2 ← F2 − (-3)F4; F3 ← F3 − (3)F4.

Rangos: r(A)=4, r([A|b])=4, incógnitas=4. **SCD**. Solución: $`\left( 5, \  -3, \  4, \  1\right)`$. Se verifica sustituyendo en las ecuaciones originales.

</details>

---

### Ejercicio 2.7

Resolver 3$`\begin{bmatrix}a & b \\ c & d\end{bmatrix}`$=$`\begin{bmatrix}a & 6 \\ -1 & - d\end{bmatrix}`$+$`\begin{bmatrix}4 & a + b \\ c + d - 1 & 2 d + 3\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

Igualando entradas: 2a=4; 2b−a=6; 2c−d=−2; 2d=3. **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}2 & 0 & 0 & 0 & 4 \\ -1 & 2 & 0 & 0 & 6 \\ 0 & 0 & 2 & -1 & -2 \\ 0 & 0 & 0 & 2 & 3\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 0 & 2 \\ 0 & 1 & 0 & 0 & 4 \\ 0 & 0 & 1 & 0 & - \frac{1}{4} \\ 0 & 0 & 0 & 1 & \frac{3}{2}\end{bmatrix}`$.

Operaciones: F1 ← F1/(2); F2 ← F2 − (-1)F1; F2 ← F2/(2); F3 ← F3/(2); F4 ← F4/(2); F3 ← F3 − (-1/2)F4.

Rangos: r(A)=4, r([A|b])=4, incógnitas=4. **SCD**. Solución: $`\left( 2, \  4, \  - \frac{1}{4}, \  \frac{3}{2}\right)`$. Se verifica sustituyendo en las ecuaciones originales.

</details>

---

### Ejercicio 2.8

Despejar X en 2X−5A=5X+Bᵀ, con A=$`\begin{bmatrix}2 & -1 & 4 \\ 3 & 1 & 2\end{bmatrix}`$ y B=$`\begin{bmatrix}2 & 0 \\ 1 & 4 \\ -1 & 6\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

−3X=5A+Bᵀ; X=−(5A+Bᵀ)/3=$`\begin{bmatrix}-4 & \frac{4}{3} & - \frac{19}{3} \\ -5 & -3 & - \frac{16}{3}\end{bmatrix}`$.

</details>

---

### Ejercicio 2.9

Hallar a y b para que $`\begin{bmatrix}2 & -1 \\ a & b\end{bmatrix}`$ sea idempotente.

<details>
<summary><b>Ver solución</b></summary>

Igualar A²=A: 4−a=2 → a=2; −2−b=−1 → b=−1. Las dos ecuaciones restantes se cumplen. A²=A=$`\begin{bmatrix}2 & -1 \\ 2 & -1\end{bmatrix}`$.

</details>

---

### Ejercicio 2.10

Justificar cuatro afirmaciones sobre matrices idempotentes, involutivas, producto no nulo y conmutatividad.

a) $`\begin{bmatrix}-1 & 3 & 5 \\ 1 & -3 & -5 \\ -1 & 3 & 5\end{bmatrix}`$ es idempotente.

b) $`\begin{bmatrix}-1 & -1 & -1 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}`$ es involutiva.

c) El producto de dos matrices no nulas es no nulo.

d) $`\begin{bmatrix}-1 & 0 \\ 0 & 4\end{bmatrix}`$ y $`\begin{bmatrix}0 & 5 \\ 7 & 0\end{bmatrix}`$ conmutan.

<details>
<summary><b>Ver solución</b></summary>

a) $`\begin{bmatrix}-1 & 3 & 5 \\ 1 & -3 & -5 \\ -1 & 3 & 5\end{bmatrix}`$ tiene A²=$`\begin{bmatrix}-1 & 3 & 5 \\ 1 & -3 & -5 \\ -1 & 3 & 5\end{bmatrix}`$: V.

 b) $`\begin{bmatrix}-1 & -1 & -1 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}`$ cumple B²=$`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}`$: V.

 c) F: diag(1,0)·diag(0,1)=0, ambas no nulas.

 d) F: AB=$`\begin{bmatrix}0 & -5 \\ 28 & 0\end{bmatrix}`$ vs BA=$`\begin{bmatrix}0 & 20 \\ -7 & 0\end{bmatrix}`$.

</details>

---

### Ejercicio 2.11

Demostrar las siete identidades de tipos matriciales.

a) A+Aᵀ simétrica; b) involutiva ⇒ A=A⁻¹; c) A−Aᵀ antisimétrica; d) AAᵀ simétrica; e) idempotente ⇒ (A−I)²=I−A; f) producto de idempotentes que conmutan es idempotente; g) involutiva ⇔ (I−A)(I+A)=0.

<details>
<summary><b>Ver solución</b></summary>

a) (A+Aᵀ)ᵀ=Aᵀ+A=A+Aᵀ.

 b) A²=I implica A⁻¹=A.

 c) (A−Aᵀ)ᵀ=Aᵀ−A=−(A−Aᵀ).

 d) (AAᵀ)ᵀ=AAᵀ.

 e) (A−I)²=A²−2A+I=I−A.

 f) (AB)²=ABAB=A²B²=AB usando AB=BA.

 g) (I−A)(I+A)=I−A²=0 si y solo si A²=I.

</details>

---

### Ejercicio 2.12

Desarrollar (A+B)²; estudiar el caso conmutativo.

<details>
<summary><b>Ver solución</b></summary>

a) A²+AB+BA+B². b) Si AB=BA, resulta A²+2AB+B². c) La diferencia es BA−AB, entonces la desigualdad se cumple exactamente cuando AB≠BA.

</details>
