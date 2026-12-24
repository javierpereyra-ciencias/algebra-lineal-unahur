# Unidad 6 · Autovalores, autovectores y diagonalización

[← Volver al índice](../README.md) · [Descargar en PDF](unidad-6.pdf)

Guía de problemas 2026, ejercicios 6.1–6.30.

> Material de estudio no oficial, elaborado con asistencia de IA. Las consignas se reformulan.

---

## Lo que hay que saber

Resolver det(λI−A)=0. Para cada raíz, hallar el núcleo de A−λI. La dimensión del autoespacio es su multiplicidad geométrica, a lo sumo la algebraica. Hay diagonalización real si existe una base real de autovectores. Las columnas de P son esos vectores y D coloca sus autovalores en el mismo orden.

---

## Problemas básicos



---

### Ejercicio 6.1

Escribir las ecuaciones características de las matrices de la familia 1.

- **1.** $`\begin{bmatrix}3 & 0 \\ 8 & -1\end{bmatrix}`$
- **2.** $`\begin{bmatrix}10 & -9 \\ 4 & -2\end{bmatrix}`$
- **3.** $`\begin{bmatrix}0 & 3 \\ 4 & 0\end{bmatrix}`$
- **4.** $`\begin{bmatrix}-2 & -7 \\ 1 & 2\end{bmatrix}`$
- **5.** $`\begin{bmatrix}0 & 0 \\ 0 & 0\end{bmatrix}`$
- **6.** $`\begin{bmatrix}1 & 0 \\ 0 & 1\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**a.** A=$`\begin{bmatrix}3 & 0 \\ 8 & -1\end{bmatrix}`$. p(λ)=$`\left(\lambda - 3\right) \left(\lambda + 1\right)`$=0.

**b.** A=$`\begin{bmatrix}10 & -9 \\ 4 & -2\end{bmatrix}`$. p(λ)=$`\left(\lambda - 4\right)^{2}`$=0.

**c.** A=$`\begin{bmatrix}0 & 3 \\ 4 & 0\end{bmatrix}`$. p(λ)=$`\lambda^{2} - 12`$=0.

**d.** A=$`\begin{bmatrix}-2 & -7 \\ 1 & 2\end{bmatrix}`$. p(λ)=$`\lambda^{2} + 3`$=0.

**e.** A=$`\begin{bmatrix}0 & 0 \\ 0 & 0\end{bmatrix}`$. p(λ)=$`\lambda^{2}`$=0.

**f.** A=$`\begin{bmatrix}1 & 0 \\ 0 & 1\end{bmatrix}`$. p(λ)=$`\left(\lambda - 1\right)^{2}`$=0.

</details>

---

### Ejercicio 6.2

Hallar los autovalores de las matrices de la familia 1.

- **1.** $`\begin{bmatrix}3 & 0 \\ 8 & -1\end{bmatrix}`$
- **2.** $`\begin{bmatrix}10 & -9 \\ 4 & -2\end{bmatrix}`$
- **3.** $`\begin{bmatrix}0 & 3 \\ 4 & 0\end{bmatrix}`$
- **4.** $`\begin{bmatrix}-2 & -7 \\ 1 & 2\end{bmatrix}`$
- **5.** $`\begin{bmatrix}0 & 0 \\ 0 & 0\end{bmatrix}`$
- **6.** $`\begin{bmatrix}1 & 0 \\ 0 & 1\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**a.** A=$`\begin{bmatrix}3 & 0 \\ 8 & -1\end{bmatrix}`$. p(λ)=$`\left(\lambda - 3\right) \left(\lambda + 1\right)`$=0. Raíces (con multiplicidad): $`3`$ (1), $`-1`$ (1).

**b.** A=$`\begin{bmatrix}10 & -9 \\ 4 & -2\end{bmatrix}`$. p(λ)=$`\left(\lambda - 4\right)^{2}`$=0. Raíces (con multiplicidad): $`4`$ (2).

**c.** A=$`\begin{bmatrix}0 & 3 \\ 4 & 0\end{bmatrix}`$. p(λ)=$`\lambda^{2} - 12`$=0. Raíces (con multiplicidad): $`- 2 \sqrt{3}`$ (1), $`2 \sqrt{3}`$ (1).

**d.** A=$`\begin{bmatrix}-2 & -7 \\ 1 & 2\end{bmatrix}`$. p(λ)=$`\lambda^{2} + 3`$=0. Raíces (con multiplicidad): $`- \sqrt{3} i`$ (1), $`\sqrt{3} i`$ (1).

**e.** A=$`\begin{bmatrix}0 & 0 \\ 0 & 0\end{bmatrix}`$. p(λ)=$`\lambda^{2}`$=0. Raíces (con multiplicidad): $`0`$ (2).

**f.** A=$`\begin{bmatrix}1 & 0 \\ 0 & 1\end{bmatrix}`$. p(λ)=$`\left(\lambda - 1\right)^{2}`$=0. Raíces (con multiplicidad): $`1`$ (2).

</details>

---

### Ejercicio 6.3

Hallar bases de los autoespacios de las matrices de la familia 1.

- **1.** $`\begin{bmatrix}3 & 0 \\ 8 & -1\end{bmatrix}`$
- **2.** $`\begin{bmatrix}10 & -9 \\ 4 & -2\end{bmatrix}`$
- **3.** $`\begin{bmatrix}0 & 3 \\ 4 & 0\end{bmatrix}`$
- **4.** $`\begin{bmatrix}-2 & -7 \\ 1 & 2\end{bmatrix}`$
- **5.** $`\begin{bmatrix}0 & 0 \\ 0 & 0\end{bmatrix}`$
- **6.** $`\begin{bmatrix}1 & 0 \\ 0 & 1\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**a.** A=$`\begin{bmatrix}3 & 0 \\ 8 & -1\end{bmatrix}`$. p(λ)=$`\left(\lambda - 3\right) \left(\lambda + 1\right)`$=0. Raíces (con multiplicidad): $`3`$ (1), $`-1`$ (1).

λ=$`-1`$: resolver (A−λI)v=0; base $`\left( 0, \  1\right)`$, dim=1; rango=1. 

λ=$`3`$: resolver (A−λI)v=0; base $`\left( \frac{1}{2}, \  1\right)`$, dim=1; rango=1. 

**b.** A=$`\begin{bmatrix}10 & -9 \\ 4 & -2\end{bmatrix}`$. p(λ)=$`\left(\lambda - 4\right)^{2}`$=0. Raíces (con multiplicidad): $`4`$ (2).

λ=$`4`$: resolver (A−λI)v=0; base $`\left( \frac{3}{2}, \  1\right)`$, dim=1; rango=1. 

**c.** A=$`\begin{bmatrix}0 & 3 \\ 4 & 0\end{bmatrix}`$. p(λ)=$`\lambda^{2} - 12`$=0. Raíces (con multiplicidad): $`- 2 \sqrt{3}`$ (1), $`2 \sqrt{3}`$ (1).

λ=$`- 2 \sqrt{3}`$: resolver (A−λI)v=0; base $`\left( - \frac{\sqrt{3}}{2}, \  1\right)`$, dim=1; rango=1. 

λ=$`2 \sqrt{3}`$: resolver (A−λI)v=0; base $`\left( \frac{\sqrt{3}}{2}, \  1\right)`$, dim=1; rango=1. 

**d.** A=$`\begin{bmatrix}-2 & -7 \\ 1 & 2\end{bmatrix}`$. p(λ)=$`\lambda^{2} + 3`$=0. Raíces (con multiplicidad): $`- \sqrt{3} i`$ (1), $`\sqrt{3} i`$ (1).

λ=$`- \sqrt{3} i`$: resolver (A−λI)v=0; base $`\left( -2 - \sqrt{3} i, \  1\right)`$, dim=1; rango=1. Autoespacio complejo; no corresponde a un autovalor real.

λ=$`\sqrt{3} i`$: resolver (A−λI)v=0; base $`\left( -2 + \sqrt{3} i, \  1\right)`$, dim=1; rango=1. Autoespacio complejo; no corresponde a un autovalor real.

**e.** A=$`\begin{bmatrix}0 & 0 \\ 0 & 0\end{bmatrix}`$. p(λ)=$`\lambda^{2}`$=0. Raíces (con multiplicidad): $`0`$ (2).

λ=$`0`$: resolver (A−λI)v=0; base $`\left( 1, \  0\right)`$, $`\left( 0, \  1\right)`$, dim=2; rango=0. 

**f.** A=$`\begin{bmatrix}1 & 0 \\ 0 & 1\end{bmatrix}`$. p(λ)=$`\left(\lambda - 1\right)^{2}`$=0. Raíces (con multiplicidad): $`1`$ (2).

λ=$`1`$: resolver (A−λI)v=0; base $`\left( 1, \  0\right)`$, $`\left( 0, \  1\right)`$, dim=2; rango=0. 

</details>

---

### Ejercicio 6.4

Escribir las ecuaciones características de las matrices de la familia 4.

- **1.** $`\begin{bmatrix}4 & 0 & 1 \\ -2 & 1 & 0 \\ -2 & 0 & 1\end{bmatrix}`$
- **2.** $`\begin{bmatrix}3 & 0 & -5 \\ \frac{1}{5} & -1 & 0 \\ 1 & 1 & -2\end{bmatrix}`$
- **3.** $`\begin{bmatrix}-2 & 0 & 1 \\ -6 & -2 & 0 \\ 19 & 5 & -4\end{bmatrix}`$
- **4.** $`\begin{bmatrix}-1 & 0 & 1 \\ -1 & 3 & 0 \\ -4 & 13 & -1\end{bmatrix}`$
- **5.** $`\begin{bmatrix}5 & 0 & 1 \\ 1 & 1 & 0 \\ -7 & 1 & 0\end{bmatrix}`$
- **6.** $`\begin{bmatrix}5 & 6 & 2 \\ 0 & -1 & -8 \\ 1 & 0 & -2\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**a.** A=$`\begin{bmatrix}4 & 0 & 1 \\ -2 & 1 & 0 \\ -2 & 0 & 1\end{bmatrix}`$. p(λ)=$`\left(\lambda - 3\right) \left(\lambda - 2\right) \left(\lambda - 1\right)`$=0.

**b.** A=$`\begin{bmatrix}3 & 0 & -5 \\ \frac{1}{5} & -1 & 0 \\ 1 & 1 & -2\end{bmatrix}`$. p(λ)=$`\lambda \left(\lambda^{2} - 2\right)`$=0.

**c.** A=$`\begin{bmatrix}-2 & 0 & 1 \\ -6 & -2 & 0 \\ 19 & 5 & -4\end{bmatrix}`$. p(λ)=$`\left(\lambda + 8\right) \left(\lambda^{2} + 1\right)`$=0.

**d.** A=$`\begin{bmatrix}-1 & 0 & 1 \\ -1 & 3 & 0 \\ -4 & 13 & -1\end{bmatrix}`$. p(λ)=$`\left(\lambda - 2\right) \left(\lambda^{2} + \lambda + 1\right)`$=0.

**e.** A=$`\begin{bmatrix}5 & 0 & 1 \\ 1 & 1 & 0 \\ -7 & 1 & 0\end{bmatrix}`$. p(λ)=$`\left(\lambda - 2\right)^{3}`$=0.

**f.** A=$`\begin{bmatrix}5 & 6 & 2 \\ 0 & -1 & -8 \\ 1 & 0 & -2\end{bmatrix}`$. p(λ)=$`\left(\lambda - 3\right)^{2} \left(\lambda + 4\right)`$=0.

</details>

---

### Ejercicio 6.5

Hallar los autovalores de las matrices de la familia 4.

- **1.** $`\begin{bmatrix}4 & 0 & 1 \\ -2 & 1 & 0 \\ -2 & 0 & 1\end{bmatrix}`$
- **2.** $`\begin{bmatrix}3 & 0 & -5 \\ \frac{1}{5} & -1 & 0 \\ 1 & 1 & -2\end{bmatrix}`$
- **3.** $`\begin{bmatrix}-2 & 0 & 1 \\ -6 & -2 & 0 \\ 19 & 5 & -4\end{bmatrix}`$
- **4.** $`\begin{bmatrix}-1 & 0 & 1 \\ -1 & 3 & 0 \\ -4 & 13 & -1\end{bmatrix}`$
- **5.** $`\begin{bmatrix}5 & 0 & 1 \\ 1 & 1 & 0 \\ -7 & 1 & 0\end{bmatrix}`$
- **6.** $`\begin{bmatrix}5 & 6 & 2 \\ 0 & -1 & -8 \\ 1 & 0 & -2\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**a.** A=$`\begin{bmatrix}4 & 0 & 1 \\ -2 & 1 & 0 \\ -2 & 0 & 1\end{bmatrix}`$. p(λ)=$`\left(\lambda - 3\right) \left(\lambda - 2\right) \left(\lambda - 1\right)`$=0. Raíces (con multiplicidad): $`3`$ (1), $`2`$ (1), $`1`$ (1).

**b.** A=$`\begin{bmatrix}3 & 0 & -5 \\ \frac{1}{5} & -1 & 0 \\ 1 & 1 & -2\end{bmatrix}`$. p(λ)=$`\lambda \left(\lambda^{2} - 2\right)`$=0. Raíces (con multiplicidad): $`- \sqrt{2}`$ (1), $`\sqrt{2}`$ (1), $`0`$ (1).

**c.** A=$`\begin{bmatrix}-2 & 0 & 1 \\ -6 & -2 & 0 \\ 19 & 5 & -4\end{bmatrix}`$. p(λ)=$`\left(\lambda + 8\right) \left(\lambda^{2} + 1\right)`$=0. Raíces (con multiplicidad): $`-8`$ (1), $`- i`$ (1), $`i`$ (1).

**d.** A=$`\begin{bmatrix}-1 & 0 & 1 \\ -1 & 3 & 0 \\ -4 & 13 & -1\end{bmatrix}`$. p(λ)=$`\left(\lambda - 2\right) \left(\lambda^{2} + \lambda + 1\right)`$=0. Raíces (con multiplicidad): $`2`$ (1), $`- \frac{1}{2} - \frac{\sqrt{3} i}{2}`$ (1), $`- \frac{1}{2} + \frac{\sqrt{3} i}{2}`$ (1).

**e.** A=$`\begin{bmatrix}5 & 0 & 1 \\ 1 & 1 & 0 \\ -7 & 1 & 0\end{bmatrix}`$. p(λ)=$`\left(\lambda - 2\right)^{3}`$=0. Raíces (con multiplicidad): $`2`$ (3).

**f.** A=$`\begin{bmatrix}5 & 6 & 2 \\ 0 & -1 & -8 \\ 1 & 0 & -2\end{bmatrix}`$. p(λ)=$`\left(\lambda - 3\right)^{2} \left(\lambda + 4\right)`$=0. Raíces (con multiplicidad): $`-4`$ (1), $`3`$ (2).

</details>

---

### Ejercicio 6.6

Hallar bases de los autoespacios de las matrices de la familia 4.

- **1.** $`\begin{bmatrix}4 & 0 & 1 \\ -2 & 1 & 0 \\ -2 & 0 & 1\end{bmatrix}`$
- **2.** $`\begin{bmatrix}3 & 0 & -5 \\ \frac{1}{5} & -1 & 0 \\ 1 & 1 & -2\end{bmatrix}`$
- **3.** $`\begin{bmatrix}-2 & 0 & 1 \\ -6 & -2 & 0 \\ 19 & 5 & -4\end{bmatrix}`$
- **4.** $`\begin{bmatrix}-1 & 0 & 1 \\ -1 & 3 & 0 \\ -4 & 13 & -1\end{bmatrix}`$
- **5.** $`\begin{bmatrix}5 & 0 & 1 \\ 1 & 1 & 0 \\ -7 & 1 & 0\end{bmatrix}`$
- **6.** $`\begin{bmatrix}5 & 6 & 2 \\ 0 & -1 & -8 \\ 1 & 0 & -2\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**a.** A=$`\begin{bmatrix}4 & 0 & 1 \\ -2 & 1 & 0 \\ -2 & 0 & 1\end{bmatrix}`$. p(λ)=$`\left(\lambda - 3\right) \left(\lambda - 2\right) \left(\lambda - 1\right)`$=0. Raíces (con multiplicidad): $`3`$ (1), $`2`$ (1), $`1`$ (1).

λ=$`1`$: resolver (A−λI)v=0; base $`\left( 0, \  1, \  0\right)`$, dim=1; rango=2. 

λ=$`2`$: resolver (A−λI)v=0; base $`\left( - \frac{1}{2}, \  1, \  1\right)`$, dim=1; rango=2. 

λ=$`3`$: resolver (A−λI)v=0; base $`\left( -1, \  1, \  1\right)`$, dim=1; rango=2. 

**b.** A=$`\begin{bmatrix}3 & 0 & -5 \\ \frac{1}{5} & -1 & 0 \\ 1 & 1 & -2\end{bmatrix}`$. p(λ)=$`\lambda \left(\lambda^{2} - 2\right)`$=0. Raíces (con multiplicidad): $`- \sqrt{2}`$ (1), $`\sqrt{2}`$ (1), $`0`$ (1).

λ=$`0`$: resolver (A−λI)v=0; base $`\left( \frac{5}{3}, \  \frac{1}{3}, \  1\right)`$, dim=1; rango=2. 

λ=$`- \sqrt{2}`$: resolver (A−λI)v=0; base $`\left( \frac{15}{7} - \frac{5 \sqrt{2}}{7}, \  - \frac{2 \sqrt{2}}{7} - \frac{1}{7}, \  1\right)`$, dim=1; rango=2. 

λ=$`\sqrt{2}`$: resolver (A−λI)v=0; base $`\left( \frac{5 \sqrt{2}}{7} + \frac{15}{7}, \  - \frac{1}{7} + \frac{2 \sqrt{2}}{7}, \  1\right)`$, dim=1; rango=2. 

**c.** A=$`\begin{bmatrix}-2 & 0 & 1 \\ -6 & -2 & 0 \\ 19 & 5 & -4\end{bmatrix}`$. p(λ)=$`\left(\lambda + 8\right) \left(\lambda^{2} + 1\right)`$=0. Raíces (con multiplicidad): $`-8`$ (1), $`- i`$ (1), $`i`$ (1).

λ=$`-8`$: resolver (A−λI)v=0; base $`\left( - \frac{1}{6}, \  - \frac{1}{6}, \  1\right)`$, dim=1; rango=2. 

λ=$`- i`$: resolver (A−λI)v=0; base $`\left( \frac{2}{5} + \frac{i}{5}, \  - \frac{18}{25} - \frac{24 i}{25}, \  1\right)`$, dim=1; rango=2. Autoespacio complejo; no corresponde a un autovalor real.

λ=$`i`$: resolver (A−λI)v=0; base $`\left( \frac{2}{5} - \frac{i}{5}, \  - \frac{18}{25} + \frac{24 i}{25}, \  1\right)`$, dim=1; rango=2. Autoespacio complejo; no corresponde a un autovalor real.

**d.** A=$`\begin{bmatrix}-1 & 0 & 1 \\ -1 & 3 & 0 \\ -4 & 13 & -1\end{bmatrix}`$. p(λ)=$`\left(\lambda - 2\right) \left(\lambda^{2} + \lambda + 1\right)`$=0. Raíces (con multiplicidad): $`2`$ (1), $`- \frac{1}{2} - \frac{\sqrt{3} i}{2}`$ (1), $`- \frac{1}{2} + \frac{\sqrt{3} i}{2}`$ (1).

λ=$`2`$: resolver (A−λI)v=0; base $`\left( \frac{1}{3}, \  \frac{1}{3}, \  1\right)`$, dim=1; rango=2. 

λ=$`- \frac{1}{2} - \frac{\sqrt{3} i}{2}`$: resolver (A−λI)v=0; base $`\left( \frac{1}{2} + \frac{\sqrt{3} i}{2}, \  \frac{5}{26} + \frac{3 \sqrt{3} i}{26}, \  1\right)`$, dim=1; rango=2. Autoespacio complejo; no corresponde a un autovalor real.

λ=$`- \frac{1}{2} + \frac{\sqrt{3} i}{2}`$: resolver (A−λI)v=0; base $`\left( \frac{1}{2} - \frac{\sqrt{3} i}{2}, \  \frac{5}{26} - \frac{3 \sqrt{3} i}{26}, \  1\right)`$, dim=1; rango=2. Autoespacio complejo; no corresponde a un autovalor real.

**e.** A=$`\begin{bmatrix}5 & 0 & 1 \\ 1 & 1 & 0 \\ -7 & 1 & 0\end{bmatrix}`$. p(λ)=$`\left(\lambda - 2\right)^{3}`$=0. Raíces (con multiplicidad): $`2`$ (3).

λ=$`2`$: resolver (A−λI)v=0; base $`\left( - \frac{1}{3}, \  - \frac{1}{3}, \  1\right)`$, dim=1; rango=2. 

**f.** A=$`\begin{bmatrix}5 & 6 & 2 \\ 0 & -1 & -8 \\ 1 & 0 & -2\end{bmatrix}`$. p(λ)=$`\left(\lambda - 3\right)^{2} \left(\lambda + 4\right)`$=0. Raíces (con multiplicidad): $`-4`$ (1), $`3`$ (2).

λ=$`-4`$: resolver (A−λI)v=0; base $`\left( -2, \  \frac{8}{3}, \  1\right)`$, dim=1; rango=2. 

λ=$`3`$: resolver (A−λI)v=0; base $`\left( 5, \  -2, \  1\right)`$, dim=1; rango=2. 

</details>

---

### Ejercicio 6.7

Escribir las ecuaciones características de las matrices de la familia 7.

- **1.** $`\begin{bmatrix}0 & 0 & 2 & 0 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & -2 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}`$
- **2.** $`\begin{bmatrix}10 & -9 & 0 & 0 \\ 4 & -2 & 0 & 0 \\ 0 & 0 & -2 & -7 \\ 0 & 0 & 1 & 2\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**a.** A=$`\begin{bmatrix}0 & 0 & 2 & 0 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & -2 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}`$. p(λ)=$`\left(\lambda - 1\right)^{2} \left(\lambda + 1\right) \left(\lambda + 2\right)`$=0.

**b.** A=$`\begin{bmatrix}10 & -9 & 0 & 0 \\ 4 & -2 & 0 & 0 \\ 0 & 0 & -2 & -7 \\ 0 & 0 & 1 & 2\end{bmatrix}`$. p(λ)=$`\left(\lambda - 4\right)^{2} \left(\lambda^{2} + 3\right)`$=0.

</details>

---

### Ejercicio 6.8

Hallar los autovalores de las matrices de la familia 7.

- **1.** $`\begin{bmatrix}0 & 0 & 2 & 0 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & -2 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}`$
- **2.** $`\begin{bmatrix}10 & -9 & 0 & 0 \\ 4 & -2 & 0 & 0 \\ 0 & 0 & -2 & -7 \\ 0 & 0 & 1 & 2\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**a.** A=$`\begin{bmatrix}0 & 0 & 2 & 0 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & -2 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}`$. p(λ)=$`\left(\lambda - 1\right)^{2} \left(\lambda + 1\right) \left(\lambda + 2\right)`$=0. Raíces (con multiplicidad): $`1`$ (2), $`-1`$ (1), $`-2`$ (1).

**b.** A=$`\begin{bmatrix}10 & -9 & 0 & 0 \\ 4 & -2 & 0 & 0 \\ 0 & 0 & -2 & -7 \\ 0 & 0 & 1 & 2\end{bmatrix}`$. p(λ)=$`\left(\lambda - 4\right)^{2} \left(\lambda^{2} + 3\right)`$=0. Raíces (con multiplicidad): $`4`$ (2), $`- \sqrt{3} i`$ (1), $`\sqrt{3} i`$ (1).

</details>

---

### Ejercicio 6.9

Hallar bases de los autoespacios de las matrices de la familia 7.

- **1.** $`\begin{bmatrix}0 & 0 & 2 & 0 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & -2 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}`$
- **2.** $`\begin{bmatrix}10 & -9 & 0 & 0 \\ 4 & -2 & 0 & 0 \\ 0 & 0 & -2 & -7 \\ 0 & 0 & 1 & 2\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**a.** A=$`\begin{bmatrix}0 & 0 & 2 & 0 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & -2 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}`$. p(λ)=$`\left(\lambda - 1\right)^{2} \left(\lambda + 1\right) \left(\lambda + 2\right)`$=0. Raíces (con multiplicidad): $`1`$ (2), $`-1`$ (1), $`-2`$ (1).

λ=$`-2`$: resolver (A−λI)v=0; base $`\left( -1, \  0, \  1, \  0\right)`$, dim=1; rango=3. 

λ=$`-1`$: resolver (A−λI)v=0; base $`\left( -2, \  1, \  1, \  0\right)`$, dim=1; rango=3. 

λ=$`1`$: resolver (A−λI)v=0; base $`\left( 2, \  3, \  1, \  0\right)`$, $`\left( 0, \  0, \  0, \  1\right)`$, dim=2; rango=2. 

**b.** A=$`\begin{bmatrix}10 & -9 & 0 & 0 \\ 4 & -2 & 0 & 0 \\ 0 & 0 & -2 & -7 \\ 0 & 0 & 1 & 2\end{bmatrix}`$. p(λ)=$`\left(\lambda - 4\right)^{2} \left(\lambda^{2} + 3\right)`$=0. Raíces (con multiplicidad): $`4`$ (2), $`- \sqrt{3} i`$ (1), $`\sqrt{3} i`$ (1).

λ=$`4`$: resolver (A−λI)v=0; base $`\left( \frac{3}{2}, \  1, \  0, \  0\right)`$, dim=1; rango=3. 

λ=$`- \sqrt{3} i`$: resolver (A−λI)v=0; base $`\left( 0, \  0, \  -2 - \sqrt{3} i, \  1\right)`$, dim=1; rango=3. Autoespacio complejo; no corresponde a un autovalor real.

λ=$`\sqrt{3} i`$: resolver (A−λI)v=0; base $`\left( 0, \  0, \  -2 + \sqrt{3} i, \  1\right)`$, dim=1; rango=3. Autoespacio complejo; no corresponde a un autovalor real.

</details>

---

### Ejercicio 6.10

Leer por inspección los autovalores de las tres matrices triangulares/diagonales.

- **1.** $`\begin{bmatrix}-1 & 6 \\ 0 & 5\end{bmatrix}`$
- **2.** $`\begin{bmatrix}3 & 0 & 0 \\ -2 & 7 & 0 \\ 4 & 8 & 1\end{bmatrix}`$
- **3.** $`\begin{bmatrix}- \frac{1}{3} & 0 & 0 & 0 \\ 0 & - \frac{1}{3} & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & \frac{1}{2}\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

El determinante de λI−A triangular es el producto de sus entradas diagonales. a) −1,5. b) 3,7,1. c) −1/3 (doble),1,1/2.

</details>

---

### Ejercicio 6.11

Autovalores de A⁹ si A es triangular superior con diagonal (1,1/2,0,2).

$`\begin{bmatrix}1 & 3 & 7 & 11 \\ 0 & \frac{1}{2} & 3 & 8 \\ 0 & 0 & 0 & 4 \\ 0 & 0 & 0 & 2\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

La diagonal de la potencia es la potencia componente a componente. Autovalores: **1, 1/512, 0, 512**.

</details>

---

### Ejercicio 6.12

Estudiar autovalores, rangos, multiplicidades y diagonalización de $`\begin{bmatrix}4 & 0 & 1 \\ 2 & 3 & 2 \\ 1 & 0 & 4\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

A=$`\begin{bmatrix}4 & 0 & 1 \\ 2 & 3 & 2 \\ 1 & 0 & 4\end{bmatrix}`$. p(λ)=$`\left(\lambda - 5\right) \left(\lambda - 3\right)^{2}`$=0. Raíces (con multiplicidad): $`5`$ (1), $`3`$ (2).

λ=$`3`$: resolver (A−λI)v=0; base $`\left( 0, \  1, \  0\right)`$, $`\left( -1, \  0, \  1\right)`$, dim=2; rango=1. 

λ=$`5`$: resolver (A−λI)v=0; base $`\left( 1, \  2, \  1\right)`$, dim=1; rango=2. 

Multiplicidades geométricas: 3: 2 (algebraica 2), 5: 1 (algebraica 1). **Diagonalizable en ℝ**. P=$`\begin{bmatrix}0 & -1 & 1 \\ 1 & 0 & 2 \\ 0 & 1 & 1\end{bmatrix}`$, D=P⁻¹AP=$`\begin{bmatrix}3 & 0 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 5\end{bmatrix}`$.

</details>

---

### Ejercicio 6.13

Estudiar autovalores, rangos, multiplicidades y diagonalización de $`\begin{bmatrix}2 & 0 \\ 1 & 2\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

A=$`\begin{bmatrix}2 & 0 \\ 1 & 2\end{bmatrix}`$. p(λ)=$`\left(\lambda - 2\right)^{2}`$=0. Raíces (con multiplicidad): $`2`$ (2).

λ=$`2`$: resolver (A−λI)v=0; base $`\left( 0, \  1\right)`$, dim=1; rango=1. 

Multiplicidades geométricas: 2: 1 (algebraica 2). **No diagonalizable en ℝ**. La suma de dimensiones de los autoespacios es menor que el orden.

</details>

---

### Ejercicio 6.14

Estudiar autovalores, rangos, multiplicidades y diagonalización de $`\begin{bmatrix}2 & -3 \\ 1 & -1\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

A=$`\begin{bmatrix}2 & -3 \\ 1 & -1\end{bmatrix}`$. p(λ)=$`\lambda^{2} - \lambda + 1`$=0. Raíces (con multiplicidad): $`\frac{1}{2} - \frac{\sqrt{3} i}{2}`$ (1), $`\frac{1}{2} + \frac{\sqrt{3} i}{2}`$ (1).

λ=$`\frac{1}{2} - \frac{\sqrt{3} i}{2}`$: resolver (A−λI)v=0; base $`\left( \frac{3}{2} - \frac{\sqrt{3} i}{2}, \  1\right)`$, dim=1; rango=1. Autoespacio complejo; no corresponde a un autovalor real.

λ=$`\frac{1}{2} + \frac{\sqrt{3} i}{2}`$: resolver (A−λI)v=0; base $`\left( \frac{3}{2} + \frac{\sqrt{3} i}{2}, \  1\right)`$, dim=1; rango=1. Autoespacio complejo; no corresponde a un autovalor real.

Multiplicidades geométricas: 1/2 - sqrt(3)*I/2: 1 (algebraica 1), 1/2 + sqrt(3)*I/2: 1 (algebraica 1). **No diagonalizable en ℝ**. Sí es diagonalizable en ℂ (hay una base compleja).

</details>

---

### Ejercicio 6.15

Estudiar autovalores, rangos, multiplicidades y diagonalización de $`\begin{bmatrix}3 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 1 & 2\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

A=$`\begin{bmatrix}3 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 1 & 2\end{bmatrix}`$. p(λ)=$`\left(\lambda - 3\right) \left(\lambda - 2\right)^{2}`$=0. Raíces (con multiplicidad): $`3`$ (1), $`2`$ (2).

λ=$`2`$: resolver (A−λI)v=0; base $`\left( 0, \  0, \  1\right)`$, dim=1; rango=2. 

λ=$`3`$: resolver (A−λI)v=0; base $`\left( 1, \  0, \  0\right)`$, dim=1; rango=2. 

Multiplicidades geométricas: 2: 1 (algebraica 2), 3: 1 (algebraica 1). **No diagonalizable en ℝ**. La suma de dimensiones de los autoespacios es menor que el orden.

</details>

---

### Ejercicio 6.16

Estudiar autovalores, rangos, multiplicidades y diagonalización de $`\begin{bmatrix}-1 & 0 & 1 \\ -1 & 3 & 0 \\ -4 & 13 & -1\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

A=$`\begin{bmatrix}-1 & 0 & 1 \\ -1 & 3 & 0 \\ -4 & 13 & -1\end{bmatrix}`$. p(λ)=$`\left(\lambda - 2\right) \left(\lambda^{2} + \lambda + 1\right)`$=0. Raíces (con multiplicidad): $`2`$ (1), $`- \frac{1}{2} - \frac{\sqrt{3} i}{2}`$ (1), $`- \frac{1}{2} + \frac{\sqrt{3} i}{2}`$ (1).

λ=$`2`$: resolver (A−λI)v=0; base $`\left( \frac{1}{3}, \  \frac{1}{3}, \  1\right)`$, dim=1; rango=2. 

λ=$`- \frac{1}{2} - \frac{\sqrt{3} i}{2}`$: resolver (A−λI)v=0; base $`\left( \frac{1}{2} + \frac{\sqrt{3} i}{2}, \  \frac{5}{26} + \frac{3 \sqrt{3} i}{26}, \  1\right)`$, dim=1; rango=2. Autoespacio complejo; no corresponde a un autovalor real.

λ=$`- \frac{1}{2} + \frac{\sqrt{3} i}{2}`$: resolver (A−λI)v=0; base $`\left( \frac{1}{2} - \frac{\sqrt{3} i}{2}, \  \frac{5}{26} - \frac{3 \sqrt{3} i}{26}, \  1\right)`$, dim=1; rango=2. Autoespacio complejo; no corresponde a un autovalor real.

Multiplicidades geométricas: 2: 1 (algebraica 1), -1/2 - sqrt(3)*I/2: 1 (algebraica 1), -1/2 + sqrt(3)*I/2: 1 (algebraica 1). **No diagonalizable en ℝ**. Sí es diagonalizable en ℂ (hay una base compleja).

</details>

---

### Ejercicio 6.17

Estudiar autovalores, rangos, multiplicidades y diagonalización de $`\begin{bmatrix}2 & -1 & 0 & 1 \\ 0 & 2 & 1 & -1 \\ 0 & 0 & 3 & 2 \\ 0 & 0 & 0 & 3\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

A=$`\begin{bmatrix}2 & -1 & 0 & 1 \\ 0 & 2 & 1 & -1 \\ 0 & 0 & 3 & 2 \\ 0 & 0 & 0 & 3\end{bmatrix}`$. p(λ)=$`\left(\lambda - 3\right)^{2} \left(\lambda - 2\right)^{2}`$=0. Raíces (con multiplicidad): $`3`$ (2), $`2`$ (2).

λ=$`2`$: resolver (A−λI)v=0; base $`\left( 1, \  0, \  0, \  0\right)`$, dim=1; rango=3. 

λ=$`3`$: resolver (A−λI)v=0; base $`\left( -1, \  1, \  1, \  0\right)`$, dim=1; rango=3. 

Multiplicidades geométricas: 2: 1 (algebraica 2), 3: 1 (algebraica 2). **No diagonalizable en ℝ**. La suma de dimensiones de los autoespacios es menor que el orden.

</details>

---

### Ejercicio 6.18

Estudiar autovalores, rangos, multiplicidades y diagonalización de $`\begin{bmatrix}-14 & 12 \\ -20 & 17\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

A=$`\begin{bmatrix}-14 & 12 \\ -20 & 17\end{bmatrix}`$. p(λ)=$`\left(\lambda - 2\right) \left(\lambda - 1\right)`$=0. Raíces (con multiplicidad): $`2`$ (1), $`1`$ (1).

λ=$`1`$: resolver (A−λI)v=0; base $`\left( \frac{4}{5}, \  1\right)`$, dim=1; rango=1. 

λ=$`2`$: resolver (A−λI)v=0; base $`\left( \frac{3}{4}, \  1\right)`$, dim=1; rango=1. 

Multiplicidades geométricas: 1: 1 (algebraica 1), 2: 1 (algebraica 1). **Diagonalizable en ℝ**. P=$`\begin{bmatrix}4 & 3 \\ 5 & 4\end{bmatrix}`$, D=P⁻¹AP=$`\begin{bmatrix}1 & 0 \\ 0 & 2\end{bmatrix}`$.

</details>

---

### Ejercicio 6.19

Estudiar autovalores, rangos, multiplicidades y diagonalización de $`\begin{bmatrix}1 & 0 \\ 6 & -1\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

A=$`\begin{bmatrix}1 & 0 \\ 6 & -1\end{bmatrix}`$. p(λ)=$`\left(\lambda - 1\right) \left(\lambda + 1\right)`$=0. Raíces (con multiplicidad): $`1`$ (1), $`-1`$ (1).

λ=$`-1`$: resolver (A−λI)v=0; base $`\left( 0, \  1\right)`$, dim=1; rango=1. 

λ=$`1`$: resolver (A−λI)v=0; base $`\left( \frac{1}{3}, \  1\right)`$, dim=1; rango=1. 

Multiplicidades geométricas: -1: 1 (algebraica 1), 1: 1 (algebraica 1). **Diagonalizable en ℝ**. P=$`\begin{bmatrix}0 & 1 \\ 1 & 3\end{bmatrix}`$, D=P⁻¹AP=$`\begin{bmatrix}-1 & 0 \\ 0 & 1\end{bmatrix}`$.

</details>

---

### Ejercicio 6.20

Estudiar autovalores, rangos, multiplicidades y diagonalización de $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 1 \\ 0 & 1 & 1\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

A=$`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 1 \\ 0 & 1 & 1\end{bmatrix}`$. p(λ)=$`\lambda \left(\lambda - 2\right) \left(\lambda - 1\right)`$=0. Raíces (con multiplicidad): $`1`$ (1), $`2`$ (1), $`0`$ (1).

λ=$`0`$: resolver (A−λI)v=0; base $`\left( 0, \  -1, \  1\right)`$, dim=1; rango=2. 

λ=$`1`$: resolver (A−λI)v=0; base $`\left( 1, \  0, \  0\right)`$, dim=1; rango=2. 

λ=$`2`$: resolver (A−λI)v=0; base $`\left( 0, \  1, \  1\right)`$, dim=1; rango=2. 

Multiplicidades geométricas: 0: 1 (algebraica 1), 1: 1 (algebraica 1), 2: 1 (algebraica 1). **Diagonalizable en ℝ**. P=$`\begin{bmatrix}0 & 1 & 0 \\ -1 & 0 & 1 \\ 1 & 0 & 1\end{bmatrix}`$, D=P⁻¹AP=$`\begin{bmatrix}0 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 2\end{bmatrix}`$.

</details>

---

### Ejercicio 6.21

Estudiar autovalores, rangos, multiplicidades y diagonalización de $`\begin{bmatrix}2 & 0 & -2 \\ 0 & 3 & 0 \\ 0 & 0 & 3\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

A=$`\begin{bmatrix}2 & 0 & -2 \\ 0 & 3 & 0 \\ 0 & 0 & 3\end{bmatrix}`$. p(λ)=$`\left(\lambda - 3\right)^{2} \left(\lambda - 2\right)`$=0. Raíces (con multiplicidad): $`3`$ (2), $`2`$ (1).

λ=$`2`$: resolver (A−λI)v=0; base $`\left( 1, \  0, \  0\right)`$, dim=1; rango=2. 

λ=$`3`$: resolver (A−λI)v=0; base $`\left( 0, \  1, \  0\right)`$, $`\left( -2, \  0, \  1\right)`$, dim=2; rango=1. 

Multiplicidades geométricas: 2: 1 (algebraica 1), 3: 2 (algebraica 2). **Diagonalizable en ℝ**. P=$`\begin{bmatrix}1 & 0 & -2 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}`$, D=P⁻¹AP=$`\begin{bmatrix}2 & 0 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 3\end{bmatrix}`$.

</details>

---

### Ejercicio 6.22

Estudiar autovalores, rangos, multiplicidades y diagonalización de $`\begin{bmatrix}19 & -9 & -6 \\ 25 & -11 & -9 \\ 17 & -9 & -4\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

A=$`\begin{bmatrix}19 & -9 & -6 \\ 25 & -11 & -9 \\ 17 & -9 & -4\end{bmatrix}`$. p(λ)=$`\left(\lambda - 2\right) \left(\lambda - 1\right)^{2}`$=0. Raíces (con multiplicidad): $`2`$ (1), $`1`$ (2).

λ=$`1`$: resolver (A−λI)v=0; base $`\left( 1, \  \frac{4}{3}, \  1\right)`$, dim=1; rango=2. 

λ=$`2`$: resolver (A−λI)v=0; base $`\left( \frac{3}{4}, \  \frac{3}{4}, \  1\right)`$, dim=1; rango=2. 

Multiplicidades geométricas: 1: 1 (algebraica 2), 2: 1 (algebraica 1). **No diagonalizable en ℝ**. La suma de dimensiones de los autoespacios es menor que el orden.

</details>

---

### Ejercicio 6.23

Estudiar autovalores, rangos, multiplicidades y diagonalización de $`\begin{bmatrix}-1 & 4 & -2 \\ -3 & 4 & 0 \\ -3 & 1 & 3\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

A=$`\begin{bmatrix}-1 & 4 & -2 \\ -3 & 4 & 0 \\ -3 & 1 & 3\end{bmatrix}`$. p(λ)=$`\left(\lambda - 3\right) \left(\lambda - 2\right) \left(\lambda - 1\right)`$=0. Raíces (con multiplicidad): $`3`$ (1), $`2`$ (1), $`1`$ (1).

λ=$`1`$: resolver (A−λI)v=0; base $`\left( 1, \  1, \  1\right)`$, dim=1; rango=2. 

λ=$`2`$: resolver (A−λI)v=0; base $`\left( \frac{2}{3}, \  1, \  1\right)`$, dim=1; rango=2. 

λ=$`3`$: resolver (A−λI)v=0; base $`\left( \frac{1}{4}, \  \frac{3}{4}, \  1\right)`$, dim=1; rango=2. 

Multiplicidades geométricas: 1: 1 (algebraica 1), 2: 1 (algebraica 1), 3: 1 (algebraica 1). **Diagonalizable en ℝ**. P=$`\begin{bmatrix}1 & 2 & 1 \\ 1 & 3 & 3 \\ 1 & 3 & 4\end{bmatrix}`$, D=P⁻¹AP=$`\begin{bmatrix}1 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 3\end{bmatrix}`$.

</details>

---

### Ejercicio 6.24

Estudiar autovalores, rangos, multiplicidades y diagonalización de $`\begin{bmatrix}5 & 0 & 0 \\ 1 & 5 & 0 \\ 0 & 1 & 5\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

A=$`\begin{bmatrix}5 & 0 & 0 \\ 1 & 5 & 0 \\ 0 & 1 & 5\end{bmatrix}`$. p(λ)=$`\left(\lambda - 5\right)^{3}`$=0. Raíces (con multiplicidad): $`5`$ (3).

λ=$`5`$: resolver (A−λI)v=0; base $`\left( 0, \  0, \  1\right)`$, dim=1; rango=2. 

Multiplicidades geométricas: 5: 1 (algebraica 3). **No diagonalizable en ℝ**. La suma de dimensiones de los autoespacios es menor que el orden.

</details>

---

### Ejercicio 6.25

Estudiar autovalores, rangos, multiplicidades y diagonalización de $`\begin{bmatrix}0 & 0 & 0 \\ 0 & 0 & 0 \\ 3 & 0 & 1\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

A=$`\begin{bmatrix}0 & 0 & 0 \\ 0 & 0 & 0 \\ 3 & 0 & 1\end{bmatrix}`$. p(λ)=$`\lambda^{2} \left(\lambda - 1\right)`$=0. Raíces (con multiplicidad): $`0`$ (2), $`1`$ (1).

λ=$`0`$: resolver (A−λI)v=0; base $`\left( 0, \  1, \  0\right)`$, $`\left( - \frac{1}{3}, \  0, \  1\right)`$, dim=2; rango=1. 

λ=$`1`$: resolver (A−λI)v=0; base $`\left( 0, \  0, \  1\right)`$, dim=1; rango=2. 

Multiplicidades geométricas: 0: 2 (algebraica 2), 1: 1 (algebraica 1). **Diagonalizable en ℝ**. P=$`\begin{bmatrix}0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 3 & 1\end{bmatrix}`$, D=P⁻¹AP=$`\begin{bmatrix}0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1\end{bmatrix}`$.

</details>

---

### Ejercicio 6.26

Estudiar autovalores, rangos, multiplicidades y diagonalización de $`\begin{bmatrix}-2 & 0 & 0 & 0 \\ 0 & -2 & 0 & 0 \\ 0 & 0 & 3 & 0 \\ 0 & 0 & 1 & 3\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

A=$`\begin{bmatrix}-2 & 0 & 0 & 0 \\ 0 & -2 & 0 & 0 \\ 0 & 0 & 3 & 0 \\ 0 & 0 & 1 & 3\end{bmatrix}`$. p(λ)=$`\left(\lambda - 3\right)^{2} \left(\lambda + 2\right)^{2}`$=0. Raíces (con multiplicidad): $`-2`$ (2), $`3`$ (2).

λ=$`-2`$: resolver (A−λI)v=0; base $`\left( 1, \  0, \  0, \  0\right)`$, $`\left( 0, \  1, \  0, \  0\right)`$, dim=2; rango=2. 

λ=$`3`$: resolver (A−λI)v=0; base $`\left( 0, \  0, \  0, \  1\right)`$, dim=1; rango=3. 

Multiplicidades geométricas: -2: 2 (algebraica 2), 3: 1 (algebraica 2). **No diagonalizable en ℝ**. La suma de dimensiones de los autoespacios es menor que el orden.

</details>

---

### Ejercicio 6.27

Estudiar autovalores, rangos, multiplicidades y diagonalización de $`\begin{bmatrix}-2 & 0 & 0 & 0 \\ 0 & -2 & 5 & -5 \\ 0 & 0 & 3 & 0 \\ 0 & 0 & 0 & 3\end{bmatrix}`$.

<details>
<summary><b>Ver solución</b></summary>

A=$`\begin{bmatrix}-2 & 0 & 0 & 0 \\ 0 & -2 & 5 & -5 \\ 0 & 0 & 3 & 0 \\ 0 & 0 & 0 & 3\end{bmatrix}`$. p(λ)=$`\left(\lambda - 3\right)^{2} \left(\lambda + 2\right)^{2}`$=0. Raíces (con multiplicidad): $`-2`$ (2), $`3`$ (2).

λ=$`-2`$: resolver (A−λI)v=0; base $`\left( 1, \  0, \  0, \  0\right)`$, $`\left( 0, \  1, \  0, \  0\right)`$, dim=2; rango=2. 

λ=$`3`$: resolver (A−λI)v=0; base $`\left( 0, \  1, \  1, \  0\right)`$, $`\left( 0, \  -1, \  0, \  1\right)`$, dim=2; rango=2. 

Multiplicidades geométricas: -2: 2 (algebraica 2), 3: 2 (algebraica 2). **Diagonalizable en ℝ**. P=$`\begin{bmatrix}1 & 0 & 0 & 0 \\ 0 & 1 & 1 & -1 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}`$, D=P⁻¹AP=$`\begin{bmatrix}-2 & 0 & 0 & 0 \\ 0 & -2 & 0 & 0 \\ 0 & 0 & 3 & 0 \\ 0 & 0 & 0 & 3\end{bmatrix}`$.

</details>

---

## Problemas avanzados



---

### Ejercicio 6.28

Probar que 1/λ es autovalor de A⁻¹ si A es invertible y λ es autovalor de A.

<details>
<summary><b>Ver solución</b></summary>

Av=λv, v≠0. Como A invertible, λ≠0. Multiplicar por A⁻¹: v=λA⁻¹v ⇒ A⁻¹v=(1/λ)v. Conserva el autovector.

</details>

---

### Ejercicio 6.29

Probar que λ−c es autovalor de A−cI, con el mismo autovector.

<details>
<summary><b>Ver solución</b></summary>

(A−cI)v=Av−cv=(λ−c)v; v no nulo.

</details>

---

### Ejercicio 6.30

Encontrar autovalores y autoespacios de $`\begin{bmatrix}-2 & 2 & 3 \\ -2 & 3 & 2 \\ -4 & 2 & 5\end{bmatrix}`$; deducir los de A⁻¹, A−3I y A+2I.

<details>
<summary><b>Ver solución</b></summary>

A=$`\begin{bmatrix}-2 & 2 & 3 \\ -2 & 3 & 2 \\ -4 & 2 & 5\end{bmatrix}`$. p(λ)=$`\left(\lambda - 3\right) \left(\lambda - 2\right) \left(\lambda - 1\right)`$=0. Raíces (con multiplicidad): $`3`$ (1), $`2`$ (1), $`1`$ (1).

λ=$`1`$: resolver (A−λI)v=0; base $`\left( 1, \  0, \  1\right)`$, dim=1; rango=2. 

λ=$`2`$: resolver (A−λI)v=0; base $`\left( \frac{1}{2}, \  1, \  0\right)`$, dim=1; rango=2. 

λ=$`3`$: resolver (A−λI)v=0; base $`\left( 1, \  1, \  1\right)`$, dim=1; rango=2. 

**A⁻¹**: λ=1 con base (1, 0, 1); λ=1/2 con base (1/2, 1, 0); λ=1/3 con base (1, 1, 1).

**A−3I**: λ=-2 con base (1, 0, 1); λ=-1 con base (1/2, 1, 0); λ=0 con base (1, 1, 1).

**A+2I**: λ=3 con base (1, 0, 1); λ=4 con base (1/2, 1, 0); λ=5 con base (1, 1, 1).

</details>
