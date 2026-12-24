# Unidad 4 · Vectores, rectas y planos

[← Volver al índice](../README.md) · [Descargar en PDF](unidad-4.pdf)

Guía 2026, ejercicios 4.1–4.26.

> Material de estudio no oficial, elaborado con asistencia de IA. Las consignas se reformulan.

---

## Lo que hay que saber

- Norma: ||v||=√(v·v). Ortogonalidad: u·v=0. Paralelismo de vectores no nulos: uno es múltiplo del otro.
- Recta: P+t·v, v≠0. Plano: n·(X−P)=0, n≠0.
- En ℝ³ dos rectas no paralelas pueden ser alabeadas; resolver las tres coordenadas.

---

## Problemas básicos



---

### Ejercicio 4.1

Graficar u=(2,3), v=(4,−1), w=(−3,2), sumar u+v y calcular 2u−w.

<details>
<summary><b>Ver solución</b></summary>

Por componentes: u+v=(6,2), 2u−w=(7,4). El paralelogramo tiene vértices O,u,v,u+v.

![Vectores y regla del paralelogramo](img/4-1-vectores.png)

</details>

---

### Ejercicio 4.2

Obtener la norma de (−4,4), (1,√3), (6,−8).

<details>
<summary><b>Ver solución</b></summary>

Por raíz de suma de cuadrados: √32=4√2, √4=2, √100=10.

</details>

---

### Ejercicio 4.3

Para a=(−2,5), b=(2,−8), calcular (2/5)a, 3(a+b) y ||4a−3b||.

<details>
<summary><b>Ver solución</b></summary>

1. (-4/5, 2). 2. (0, -9). 3. 4a−3b=(-14, 44); norma 2*sqrt(533).

</details>

---

### Ejercicio 4.4

Probar que (3/5,4/5) es unitario.

<details>
<summary><b>Ver solución</b></summary>

||v||²=9/25+16/25=1; por tanto ||v||=1.

</details>

---

### Ejercicio 4.5

Clasificar tres pares de vectores: (3,5)/(−6,−10), (−2,9)/(6,10), (7,0)/(0,−23).

<details>
<summary><b>Ver solución</b></summary>

1. v=−2u: paralelos antiparalelos. 2. u·v=78≠0 y determinante −74≠0: ninguno. 3. u·v=0: ortogonales.

![Pares de vectores](img/4-5-pares.png)

</details>

---

### Ejercicio 4.6

Decidir pertenencia de los seis puntos dados a sus rectas.

1. (3,5)+λ(1,−2), P=(1,1).
2. (3,−2)+α(1,1), P=(5/2,−5/2).
3. 2x+y=3, P=(0,3).
4. 4x−3y=−2, P=(1,−2).
5. (4,3)+t(5,−2), P=(−6,7).
6. (−8,11)+t(2,−3), P=(−1,2).

<details>
<summary><b>Ver solución</b></summary>

1. x impone λ=−2, da y=9≠1: no. 2. (5/2,−5/2) da α=−1/2 en ambas: sí. 3. (0,3) satisface 2x+y=3: sí. 4. (1,−2) da 10≠−2: no. 5. (−6,7): t=−2 en ambas: sí. 6. (−1,2): x impone t=7/2, y impone t=3: no.

</details>

---

### Ejercicio 4.7

Obtener las tres representaciones de las trece rectas de la guía.

1. Origen y dirección (2,−1).
2. (0,−2), dirección (2,1).
3. (1,−2), dirección (2,1).
4. P=(1,−1), Q=(3,2).
5. P=(2,−3), Q=(3,−3).
6. A=(2,−3), B=(0,1).
7. Abscisa 5.
8. 5x−7y=1.
9. Paralela a y=3 por (2,−1).
10. Paralela a −x+3y=2 por (2,−1).
11. Dirección de A=(1,−2) a B=(1,−1), por Q=(3,1).
12. Origen y perpendicular a (−2,3).
13. (−2,3), perpendicular a (1,−4).

<details>
<summary><b>Ver solución</b></summary>

**1.** Vectorial: (0, 0)+t(2, -1). Paramétricas: x=2*t, y=-t. Implícita: -x - 2*y=0.

**2.** Vectorial: (0, -2)+t(2, 1). Paramétricas: x=2*t, y=t - 2. Implícita: x - 2*y=4.

**3.** Vectorial: (1, -2)+t(2, 1). Paramétricas: x=2*t + 1, y=t - 2. Implícita: x - 2*y=5.

**4.** Vectorial: (1, -1)+t(2, 3). Paramétricas: x=2*t + 1, y=3*t - 1. Implícita: 3*x - 2*y=5.

**5.** Vectorial: (2, -3)+t(1, 0). Paramétricas: x=t + 2, y=-3. Implícita: -y=3.

**6.** Vectorial: (2, -3)+t(-2, 4). Paramétricas: x=2 - 2*t, y=4*t - 3. Implícita: 4*x + 2*y=2.

**7.** Vectorial: (5, 0)+t(0, 1). Paramétricas: x=5, y=t. Implícita: x=5.

**8.** Vectorial: (3, 2)+t(7, 5). Paramétricas: x=7*t + 3, y=5*t + 2. Implícita: 5*x - 7*y=1.

**9.** Vectorial: (2, -1)+t(1, 0). Paramétricas: x=t + 2, y=-1. Implícita: -y=1.

**10.** Vectorial: (2, -1)+t(3, 1). Paramétricas: x=3*t + 2, y=t - 1. Implícita: x - 3*y=5.

**11.** Vectorial: (3, 1)+t(0, 1). Paramétricas: x=3, y=t + 1. Implícita: x=3.

**12.** Vectorial: (0, 0)+t(3, 2). Paramétricas: x=3*t, y=2*t. Implícita: 2*x - 3*y=0.

**13.** Vectorial: (-2, 3)+t(4, 1). Paramétricas: x=4*t - 2, y=t + 3. Implícita: x - 4*y=-14.

</details>

---

### Ejercicio 4.8

Hallar un vector normal a ambos vectores en cada par.

- **1.** (-7, 3, 1), (2, 0, 4)
- **2.** (-1, -1, -1), (2, 0, 2)

<details>
<summary><b>Ver solución</b></summary>

**1.** u=(-7, 3, 1), v=(2, 0, 4): u×v=(12, 30, -6); el producto escalar con ambos es 0.

**2.** u=(-1, -1, -1), v=(2, 0, 2): u×v=(-2, 0, 2); el producto escalar con ambos es 0.

</details>

---

### Ejercicio 4.9

Rectas espaciales: a) punto (1,2,−1) y dirección (2,−1,3); b) origen y dirección (2,3,−4); c) por (1,5,1) y (−4,2,3). Verificar P=(1,1,1), Q=(5,0,5) en a).

<details>
<summary><b>Ver solución</b></summary>

1a) Vectorial: (1, 2, -1)+t(2, -1, 3). Paramétricas: x=2*t + 1, y=2 - t, z=3*t - 1.

1b) Vectorial: (0, 0, 0)+t(2, 3, -4). Paramétricas: x=2*t, y=3*t, z=-4*t.

1c) Vectorial: (1, 5, 1)+t(-5, -3, 2). Paramétricas: x=1 - 5*t, y=5 - 3*t, z=2*t + 1.

2. P no: x impone t=0 y y debería ser 2. Q sí, t=2. 3. O y (2,3,−4), con t=0,1.

</details>

---

### Ejercicio 4.10

Obtener los planos indicados por (P,n): ((1,2,−1),(−1,2,3)); ((1,1,−1),(1,1,0)); ((2,−1,0),(1,0,−1)).

<details>
<summary><b>Ver solución</b></summary>

a) Normal (-1, 2, 3), ecuación -x + 2*y + 3*z=0. Vectorial: (1, 2, -1)+u(2, 1, 0)+v(3, 0, 1).

b) Normal (1, 1, 0), ecuación x + y=2. Vectorial: (1, 1, -1)+u(-1, 1, 0)+v(0, 0, 1).

c) Normal (1, 0, -1), ecuación x - z=2. Vectorial: (2, -1, 0)+u(0, 1, 0)+v(1, 0, 1).

Dos puntos de a): (1,2,−1) y (0,0,0). El origen sí pertenece; (1,1,1) da −1+2+3=4≠0, no.

</details>

---

### Ejercicio 4.11

Encontrar el plano que contiene cada terna de puntos.

- **1.** (-2, 1, 1), (0, 2, 3), (1, 0, -1)
- **2.** (3, 2, 1), (2, 1, -1), (-1, 3, 2)

<details>
<summary><b>Ver solución</b></summary>

**1.** P=(-2, 1, 1), Q=(0, 2, 3), R=(1, 0, -1); n=(Q−P)×(R−P). Normal (0, 10, -5), ecuación 10*y - 5*z=5. Vectorial: (-2, 1, 1)+u(1, 0, 0)+v(0, 1/2, 1).

**2.** P=(3, 2, 1), Q=(2, 1, -1), R=(-1, 3, 2); n=(Q−P)×(R−P). Normal (1, 9, -5), ecuación x + 9*y - 5*z=16. Vectorial: (3, 2, 1)+u(-9, 1, 0)+v(5, 0, 1).

</details>

---

### Ejercicio 4.12

Obtener las rectas de intersección de los pares de planos.

1. −2x+3y+7z=−2 y x+2y−3z=−5.
2. 3x−5y+2z=0 y z=0.

<details>
<summary><b>Ver solución</b></summary>

1. −2x+3y+7z=−2, x+2y−3z=−5. **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}-2 & 3 & 7 & -2 \\ 1 & 2 & -3 & -5\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & - \frac{23}{7} & - \frac{11}{7} \\ 0 & 1 & \frac{1}{7} & - \frac{12}{7}\end{bmatrix}`$.

Operaciones: F1 ← F1/(-2); F2 ← F2 − (1)F1; F2 ← F2/(7/2); F1 ← F1 − (-3/2)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=3. **SCI**. Solución: $`\left( \frac{23 x_{3}}{7} - \frac{11}{7}, \  - \frac{x_{3}}{7} - \frac{12}{7}, \  x_{3}\right)`$. Variables libres: x_3. Se verifica sustituyendo en las ecuaciones originales. Además, Vectorial: (-11/7, -12/7, 0)+t(23/7, -1/7, 1). Paramétricas: x=23*t/7 - 11/7, y=-t/7 - 12/7, z=t.

2. 3x−5y+2z=0, z=0. Vectorial: (0, 0, 0)+t(5, 3, 0). Paramétricas: x=5*t, y=3*t, z=0.

</details>

---

## Problemas avanzados



---

### Ejercicio 4.13

Clasificar las diez expresiones como vectores o escalares.

−a, ||a||, a+b, a·b, α(a·b), αa, αβ, ||a+b||, a·(a+b), a/β.

<details>
<summary><b>Ver solución</b></summary>

1 vector; 2 escalar; 3 vector; 4 escalar; 5 escalar; 6 vector; 7 escalar; 8 escalar; 9 escalar; 10 vector (β≠0).

</details>

---

### Ejercicio 4.14

Escribir (5,−4) como combinación de (4,1) y (1,2).

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}4 & 1 & 5 \\ 1 & 2 & -4\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 2 \\ 0 & 1 & -3\end{bmatrix}`$.

Operaciones: F1 ← F1/(4); F2 ← F2 − (1)F1; F2 ← F2/(7/4); F1 ← F1 − (1/4)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=2. **SCD**. Solución: $`\left( 2, \  -3\right)`$. Se verifica sustituyendo en las ecuaciones originales.

</details>

---

### Ejercicio 4.15

Despejar x si 3a−5b+2x=0, a=(−3,1), b=(−2,5).

<details>
<summary><b>Ver solución</b></summary>

x=(5b−3a)/2=(-1/2, 11).

</details>

---

### Ejercicio 4.16

Obtener t para que (t,t+1) tenga norma √5.

<details>
<summary><b>Ver solución</b></summary>

t²+(t+1)²=5 → 2t²+2t−4=0 → (t+2)(t−1)=0. **t=−2 o 1**.

</details>

---

### Ejercicio 4.17

Vector de norma 4 con dirección y sentido de (−6,8).

<details>
<summary><b>Ver solución</b></summary>

||a||=10; 4a/10=(−12/5,16/5).

</details>

---

### Ejercicio 4.18

Para u=(−3,6), v=(2,α), hallar α por ortogonalidad y paralelismo.

<details>
<summary><b>Ver solución</b></summary>

Ortogonalidad: −6+6α=0 → α=1. Paralelismo: det columnas=−3α−12=0 → α=−4.

</details>

---

### Ejercicio 4.19

Para u=(1,α), v=(2,β), describir los pares ortogonales y paralelos.

<details>
<summary><b>Ver solución</b></summary>

Ortogonales: 2+αβ=0, α≠0, β=−2/α. Paralelos: β=2α, α libre.

</details>

---

### Ejercicio 4.20

Calcular las intersecciones de las rectas y clasificarlas.

- **1.** L₁=(2, 1)+t(3, 2); L₂=(1, 2)+u(1, -1).
- **2.** L₁=(0, 2)+t(4, 2); L₂=(1, 6)+u(1, -3).
- **3.** L₁=(0, 4)+t(1, 0); L₂=(1, 2)+u(1, 1).

<details>
<summary><b>Ver solución</b></summary>

**1.** Vectorial: (2, 1)+t(3, 2). Paramétricas: x=3*t + 2, y=2*t + 1. Implícita: 2*x - 3*y=1. / Vectorial: (1, 2)+t(1, -1). Paramétricas: x=t + 1, y=2 - t. Implícita: -x - y=-3. Igualando coordenadas, parámetros (0, 1). Secantes: punto (2, 1).

**2.** Vectorial: (0, 2)+t(4, 2). Paramétricas: x=4*t, y=2*t + 2. Implícita: 2*x - 4*y=-8. / Vectorial: (1, 6)+t(1, -3). Paramétricas: x=t + 1, y=6 - 3*t. Implícita: -3*x - y=-9. Igualando coordenadas, parámetros (1/2, 1). Secantes: punto (2, 3).

**3.** Vectorial: (0, 4)+t(1, 0). Paramétricas: x=t, y=4. Implícita: -y=-4. / Vectorial: (1, 2)+t(1, 1). Paramétricas: x=t + 1, y=t + 2. Implícita: x - y=-1. Igualando coordenadas, parámetros (3, 2). Secantes: punto (3, 4).

</details>

---

### Ejercicio 4.21

Calcular las intersecciones de las rectas y clasificarlas.

- **1.** L₁=(2, 1)+t(3, 2); L₂=(1, 2)+u(1, -1).
- **2.** L₁=(0, 2)+t(4, 2); L₂=(1, 6)+u(1, -3).
- **3.** L₁=(0, 4)+t(1, 0); L₂=(1, 2)+u(1, 1).
- **4.** L₁=(4, 0)+t(2, 1); L₂=(4, 0)+u(2, 1).
- **5.** L₁=(0, 5)+t(1, -3); L₂=(1, 1)+u(-1, 3).

<details>
<summary><b>Ver solución</b></summary>

**1.** Vectorial: (2, 1)+t(3, 2). Paramétricas: x=3*t + 2, y=2*t + 1. Implícita: 2*x - 3*y=1. / Vectorial: (1, 2)+t(1, -1). Paramétricas: x=t + 1, y=2 - t. Implícita: -x - y=-3. Igualando coordenadas, parámetros (0, 1). Secantes: punto (2, 1).

**2.** Vectorial: (0, 2)+t(4, 2). Paramétricas: x=4*t, y=2*t + 2. Implícita: 2*x - 4*y=-8. / Vectorial: (1, 6)+t(1, -3). Paramétricas: x=t + 1, y=6 - 3*t. Implícita: -3*x - y=-9. Igualando coordenadas, parámetros (1/2, 1). Secantes: punto (2, 3).

**3.** Vectorial: (0, 4)+t(1, 0). Paramétricas: x=t, y=4. Implícita: -y=-4. / Vectorial: (1, 2)+t(1, 1). Paramétricas: x=t + 1, y=t + 2. Implícita: x - y=-1. Igualando coordenadas, parámetros (3, 2). Secantes: punto (3, 4).

**4.** Vectorial: (4, 0)+t(2, 1). Paramétricas: x=2*t + 4, y=t. Implícita: x - 2*y=4. / Vectorial: (4, 0)+t(2, 1). Paramétricas: x=2*t + 4, y=t. Implícita: x - 2*y=4. Coincidentes: Vectorial: (4, 0)+t(2, 1). Paramétricas: x=2*t + 4, y=t. Implícita: x - 2*y=4.

**5.** Vectorial: (0, 5)+t(1, -3). Paramétricas: x=t, y=5 - 3*t. Implícita: -3*x - y=-5. / Vectorial: (1, 1)+t(-1, 3). Paramétricas: x=1 - t, y=3*t + 1. Implícita: 3*x + y=4. Sin intersección: paralelas distintas.

</details>

---

### Ejercicio 4.22

Verificar que (4,5,0) no pertenece al generado de (1,2,−3), (5,7,1), (6,9,−2).

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 5 & 6 & 4 \\ 2 & 7 & 9 & 5 \\ -3 & 1 & -2 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 1 & 0 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}`$.

Operaciones: F2 ← F2 − (2)F1; F3 ← F3 − (-3)F1; F2 ← F2/(-3); F1 ← F1 − (5)F2; F3 ← F3 − (16)F2; F3 ← F3/(-4); F1 ← F1 − (-1)F3; F2 ← F2 − (1)F3.

Rangos: r(A)=2, r([A|b])=3, incógnitas=3. Hay una fila contradictoria; **SI (sin solución)**.

</details>

---

### Ejercicio 4.23

Resolver c₁(2,7,8)+c₂(1,−1,3)+c₃(3,6,11)=0.

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}2 & 1 & 3 & 0 \\ 7 & -1 & 6 & 0 \\ 8 & 3 & 11 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 1 & 0 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F1 ← F1/(2); F2 ← F2 − (7)F1; F3 ← F3 − (8)F1; F2 ← F2/(-9/2); F1 ← F1 − (1/2)F2; F3 ← F3 − (-1)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=3. **SCI**. Solución: $`\left( - x_{3}, \  - x_{3}, \  x_{3}\right)`$. Variables libres: x_3. Se verifica sustituyendo en las ecuaciones originales.

</details>

---

### Ejercicio 4.24

Demostrar identidad del paralelogramo, polarización e identidad de Lagrange.

1. ||u+v||²+||u−v||²=2||u||²+2||v||².
2. u·v=(||u+v||²−||u−v||²)/4.
3. ||u×v||²=||u||²||v||²−(u·v)².

<details>
<summary><b>Ver solución</b></summary>

1. Expandir ||u±v||²=||u||²±2u·v+||v||²; al sumar se cancelan los términos mixtos.

2. Restar las expansiones: diferencia 4u·v.

3. Expandir Σᵢ<ⱼ(uᵢvⱼ−uⱼvᵢ)²; da Σuᵢ²Σvⱼ²−(Σuᵢvᵢ)², que en ℝ³ es ||u×v||².

</details>

---

### Ejercicio 4.25

Demostrar el producto mixto como determinante y evaluarlo para u=(−1,4,7), v=(6,−7,3), w=(4,0,1).

<details>
<summary><b>Ver solución</b></summary>

Expandiendo el determinante por la fila u quedan las tres componentes de v×w multiplicadas por u, igual al producto escalar. v×w=(-7, 6, 28), u·(v×w)=227.

</details>

---

### Ejercicio 4.26

Clasificar y resolver los cinco bloques de intersecciones.

**Rectas en ℝ²:**
- (2, 1)+t(3, 2) y (0, 9)+u(1, -4)
- (5, 0)+t(2, 1) y (2, -1)+u(2, 1)
- (0, -3)+t(1, 2) y (0, -3)+u(1, 2)

**Rectas en ℝ³:**
- (2, 1, 3)+t(1, 2, -1) y (2, 1, 3)+u(-1, 3, 1)
- (1, -3, 0)+t(2, -1, 4) y (2, 5, -1)+u(-4, 2, -8)
- (3, 0, 1)+t(-1, 2, 4) y (2, 2, 5)+u(1, -2, -4)
- (1, 0, 2)+t(1, -1, 3) y (0, 2, 1)+u(2, 1, 0)

**Planos:**
- **1.** $`2 x_{1} + 3 x_{2} - x_{3}=-3`$; $`x_{1} - 2 x_{2} + 4 x_{3}=5`$
- **2.** $`3 x_{1} + x_{2} + x_{3}=6`$; $`4 x_{1} + 6 x_{2} - 2 x_{3}=12`$
- **3.** $`2 x_{1} - x_{2} + 3 x_{3}=4`$; $`2 x_{1} - x_{2} + 3 x_{3}=4`$

**Recta y plano:**
- (1, -1, 0)+t(1, 2, 3); plano normal (2, -1, 1), n·X=5
- (2, 1, 0)+t(3, -1, 2); plano normal (1, 5, 1), n·X=4
- (2, 0, -1)+t(2, 1, -3); plano normal (1, -5, -1), n·X=3

**Tres planos:**
- **1.** $`x_{1} - 2 x_{2} + x_{3}=3`$; $`2 x_{1} - 4 x_{2} + 2 x_{3}=6`$; $`- x_{1} + 2 x_{2} - x_{3}=-3`$
- **2.** $`2 x_{1} + x_{2} - 3 x_{3}=4`$; $`4 x_{1} + 2 x_{2} - 6 x_{3}=12`$; $`- 2 x_{1} - x_{2} + 3 x_{3}=5`$
- **3.** $`x_{1} + 3 x_{2} - x_{3}=2`$; $`2 x_{1} + 6 x_{2} - 2 x_{3}=4`$; $`3 x_{1} - x_{2} + 2 x_{3}=5`$
- **4.** $`x_{1} - x_{2} + x_{3}=2`$; $`2 x_{1} + x_{2} - x_{3}=1`$; $`x_{1} + 2 x_{2} + 2 x_{3}=9`$
- **5.** $`x_{1} + x_{2} + x_{3}=1`$; $`2 x_{1} + 2 x_{2} + 2 x_{3}=4`$; $`- 3 x_{1} - 3 x_{2} - 3 x_{3}=9`$

<details>
<summary><b>Ver solución</b></summary>

**Rectas en ℝ²**

1. Igualando coordenadas, parámetros (0, 2). Secantes: punto (2, 1).

2. Sin intersección: paralelas distintas.

3. Coincidentes: Vectorial: (0, -3)+t(1, 2). Paramétricas: x=t, y=2*t - 3. Implícita: 2*x - y=3.

**Rectas en ℝ³**

1. Igualando coordenadas, parámetros (0, 0). Secantes: punto (2, 1, 3).

2. Sin intersección: paralelas distintas.

3. Coincidentes: Vectorial: (3, 0, 1)+t(-1, 2, 4). Paramétricas: x=3 - t, y=2*t, z=4*t + 1.

4. Sin intersección: alabeadas (si están en ℝ³).

**Dos planos**

1. - $`2 x_{1} + 3 x_{2} - x_{3}=-3`$; $`x_{1} - 2 x_{2} + 4 x_{3}=5`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}2 & 3 & -1 & -3 \\ 1 & -2 & 4 & 5\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & \frac{10}{7} & \frac{9}{7} \\ 0 & 1 & - \frac{9}{7} & - \frac{13}{7}\end{bmatrix}`$.

Operaciones: F1 ← F1/(2); F2 ← F2 − (1)F1; F2 ← F2/(-7/2); F1 ← F1 − (3/2)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=3. **SCI**. Solución: $`\left( \frac{9}{7} - \frac{10 x_{3}}{7}, \  \frac{9 x_{3}}{7} - \frac{13}{7}, \  x_{3}\right)`$. Variables libres: x_3. Se verifica sustituyendo en las ecuaciones originales.

2. - $`3 x_{1} + x_{2} + x_{3}=6`$; $`4 x_{1} + 6 x_{2} - 2 x_{3}=12`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}3 & 1 & 1 & 6 \\ 4 & 6 & -2 & 12\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & \frac{4}{7} & \frac{12}{7} \\ 0 & 1 & - \frac{5}{7} & \frac{6}{7}\end{bmatrix}`$.

Operaciones: F1 ← F1/(3); F2 ← F2 − (4)F1; F2 ← F2/(14/3); F1 ← F1 − (1/3)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=3. **SCI**. Solución: $`\left( \frac{12}{7} - \frac{4 x_{3}}{7}, \  \frac{5 x_{3}}{7} + \frac{6}{7}, \  x_{3}\right)`$. Variables libres: x_3. Se verifica sustituyendo en las ecuaciones originales.

3. - $`2 x_{1} - x_{2} + 3 x_{3}=4`$; $`2 x_{1} - x_{2} + 3 x_{3}=4`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}2 & -1 & 3 & 4 \\ 2 & -1 & 3 & 4\end{bmatrix}`$ → $`\begin{bmatrix}1 & - \frac{1}{2} & \frac{3}{2} & 2 \\ 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F1 ← F1/(2); F2 ← F2 − (2)F1.

Rangos: r(A)=1, r([A|b])=1, incógnitas=3. **SCI**. Solución: $`\left( \frac{x_{2}}{2} - \frac{3 x_{3}}{2} + 2, \  x_{2}, \  x_{3}\right)`$. Variables libres: x_2, x_3. Se verifica sustituyendo en las ecuaciones originales.

**Recta y plano**

1. Sustituimos en el plano: 3t=2; t=2/3. Punto (5/3, 1/3, 2).

2. El parámetro se cancela: recta paralela sin intersección.

3. El parámetro se cancela: la recta está contenida en el plano.

**Tres planos**

1. - $`x_{1} - 2 x_{2} + x_{3}=3`$; $`2 x_{1} - 4 x_{2} + 2 x_{3}=6`$; $`- x_{1} + 2 x_{2} - x_{3}=-3`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & -2 & 1 & 3 \\ 2 & -4 & 2 & 6 \\ -1 & 2 & -1 & -3\end{bmatrix}`$ → $`\begin{bmatrix}1 & -2 & 1 & 3 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F2 ← F2 − (2)F1; F3 ← F3 − (-1)F1.

Rangos: r(A)=1, r([A|b])=1, incógnitas=3. **SCI**. Solución: $`\left( 2 x_{2} - x_{3} + 3, \  x_{2}, \  x_{3}\right)`$. Variables libres: x_2, x_3. Se verifica sustituyendo en las ecuaciones originales.

2. - $`2 x_{1} + x_{2} - 3 x_{3}=4`$; $`4 x_{1} + 2 x_{2} - 6 x_{3}=12`$; $`- 2 x_{1} - x_{2} + 3 x_{3}=5`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}2 & 1 & -3 & 4 \\ 4 & 2 & -6 & 12 \\ -2 & -1 & 3 & 5\end{bmatrix}`$ → $`\begin{bmatrix}1 & \frac{1}{2} & - \frac{3}{2} & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F1 ← F1/(2); F2 ← F2 − (4)F1; F3 ← F3 − (-2)F1; F2 ← F2/(4); F1 ← F1 − (2)F2; F3 ← F3 − (9)F2.

Rangos: r(A)=1, r([A|b])=2, incógnitas=3. Hay una fila contradictoria; **SI (sin solución)**.

3. - $`x_{1} + 3 x_{2} - x_{3}=2`$; $`2 x_{1} + 6 x_{2} - 2 x_{3}=4`$; $`3 x_{1} - x_{2} + 2 x_{3}=5`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 3 & -1 & 2 \\ 2 & 6 & -2 & 4 \\ 3 & -1 & 2 & 5\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & \frac{1}{2} & \frac{17}{10} \\ 0 & 1 & - \frac{1}{2} & \frac{1}{10} \\ 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F2 ← F2 − (2)F1; F3 ← F3 − (3)F1; F2 ↔ F3; F2 ← F2/(-10); F1 ← F1 − (3)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=3. **SCI**. Solución: $`\left( \frac{17}{10} - \frac{x_{3}}{2}, \  \frac{x_{3}}{2} + \frac{1}{10}, \  x_{3}\right)`$. Variables libres: x_3. Se verifica sustituyendo en las ecuaciones originales.

4. - $`x_{1} - x_{2} + x_{3}=2`$; $`2 x_{1} + x_{2} - x_{3}=1`$; $`x_{1} + 2 x_{2} + 2 x_{3}=9`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & -1 & 1 & 2 \\ 2 & 1 & -1 & 1 \\ 1 & 2 & 2 & 9\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 1 \\ 0 & 1 & 0 & \frac{3}{2} \\ 0 & 0 & 1 & \frac{5}{2}\end{bmatrix}`$.

Operaciones: F2 ← F2 − (2)F1; F3 ← F3 − (1)F1; F2 ← F2/(3); F1 ← F1 − (-1)F2; F3 ← F3 − (3)F2; F3 ← F3/(4); F2 ← F2 − (-1)F3.

Rangos: r(A)=3, r([A|b])=3, incógnitas=3. **SCD**. Solución: $`\left( 1, \  \frac{3}{2}, \  \frac{5}{2}\right)`$. Se verifica sustituyendo en las ecuaciones originales.

5. - $`x_{1} + x_{2} + x_{3}=1`$; $`2 x_{1} + 2 x_{2} + 2 x_{3}=4`$; $`- 3 x_{1} - 3 x_{2} - 3 x_{3}=9`$

  **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 1 & 1 & 1 \\ 2 & 2 & 2 & 4 \\ -3 & -3 & -3 & 9\end{bmatrix}`$ → $`\begin{bmatrix}1 & 1 & 1 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F2 ← F2 − (2)F1; F3 ← F3 − (-3)F1; F2 ← F2/(2); F1 ← F1 − (1)F2; F3 ← F3 − (12)F2.

Rangos: r(A)=1, r([A|b])=2, incógnitas=3. Hay una fila contradictoria; **SI (sin solución)**.

</details>
