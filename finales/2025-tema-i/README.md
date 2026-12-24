# Final integrador · 2025 · Tema I

[← Volver al índice](../../README.md) · [Descargar en PDF](2025-tema-i.pdf)

Modelo histórico UNAHUR. Fuente de referencia: Examen integrador de Álgebra Lineal 1401, Tema I, 2025.. Consignas abreviadas/reformuladas; no se adjunta el original.

> Material de estudio no oficial, elaborado con asistencia de IA. Las consignas se reformulan.

---

### Ejercicio 1

Tres películas suman 17 premios: Ryan obtiene cinco veces Bastardos, Titanic el doble de Ryan más uno. Plantear y resolver.

<details>
<summary><b>Ver solución</b></summary>

Sean t,r,b los premios en ese orden. t−2r=1, r−5b=0, t+r+b=17. **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & -2 & 0 & 1 \\ 0 & 1 & -5 & 0 \\ 1 & 1 & 1 & 17\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 11 \\ 0 & 1 & 0 & 5 \\ 0 & 0 & 1 & 1\end{bmatrix}`$.

Operaciones: F3 ← F3 − (1)F1; F1 ← F1 − (-2)F2; F3 ← F3 − (3)F2; F3 ← F3/(16); F1 ← F1 − (-10)F3; F2 ← F2 − (-5)F3.

Rangos: r(A)=3, r([A|b])=3, incógnitas=3. **SCD**. Solución: $`\left( 11, \  5, \  1\right)`$. Se verifica sustituyendo en las ecuaciones originales. Por tanto Titanic: 11; Ryan: 5; Bastardos: 1 (según los datos del ejercicio).

</details>

---

### Ejercicio 2

Hallar k para que x+5y−2z=1, 2x+9y+z=−1, x+6y+kz=4 tenga infinitas soluciones, y parametrizar.

<details>
<summary><b>Ver solución</b></summary>

Restar 2F₁ a F₂ da −y+5z=−3; restar F₁ a F₃ da y+(k+2)z=3. Sumando: (k+7)z=0. Para infinitas soluciones **k=−7**, con rangos 2. **Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.

$`\begin{bmatrix}1 & 5 & -2 & 1 \\ 2 & 9 & 1 & -1 \\ 1 & 6 & -7 & 4\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 23 & -14 \\ 0 & 1 & -5 & 3 \\ 0 & 0 & 0 & 0\end{bmatrix}`$.

Operaciones: F2 ← F2 − (2)F1; F3 ← F3 − (1)F1; F2 ← F2/(-1); F1 ← F1 − (5)F2; F3 ← F3 − (1)F2.

Rangos: r(A)=2, r([A|b])=2, incógnitas=3. **SCI**. Solución: $`\left( - 23 x_{3} - 14, \  5 x_{3} + 3, \  x_{3}\right)`$. Variables libres: x_3. Se verifica sustituyendo en las ecuaciones originales.

</details>

---

### Ejercicio 3

Condición de inversibilidad para $`\begin{bmatrix}0 & 1 & -1 & 0 \\ 1 & 2 & 1 & 3 \\ 0 & 2 & 0 & x \\ 0 & -4 & x & -2\end{bmatrix}`$; calcular det(4B⁻¹) si det B=6 y B es 5×5.

<details>
<summary><b>Ver solución</b></summary>

Por expansión por la primera columna, det(A)=$`\left(x - 2\right)^{2}`$. Es invertible exactamente cuando este polinomio no se anula: x≠2.

Para B de orden 5, det(4B⁻¹)=4⁵/det(B)=1024/6=**512/3**.

</details>

---

### Ejercicio 4

Completar {(1,1,−1),(1,−1,2),w} hasta una base de ℝ³: decidir para w=(−5,−1,−1), (0,0,0), (1,0,−1).

<details>
<summary><b>Ver solución</b></summary>

Probamos el determinante de las columnas: (-5, -1, -1) → 0: no; (0, 0, 0) → 0: no; (1, 0, -1) → 3: sí. Un determinante no nulo equivale a tres vectores LI.

</details>
