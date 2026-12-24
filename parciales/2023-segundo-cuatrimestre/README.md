# Matemática II · Primer parcial · 2.º cuatrimestre de 2023

[← Volver al índice](../../README.md) · [Descargar en PDF](2023-segundo-cuatrimestre.pdf)

Modelo tomado en la UNAHUR (Matemática II, 2023. Incluye congruencias e inducción, que no son temas de Álgebra Lineal). No se incluye el examen original.

> Material de un estudiante, no oficial, elaborado con asistencia de IA. Las consignas están reformuladas. Puede tener errores.

---

### Ejercicio 1

**a)** Hallá por Gauss–Jordan la inversa de $`A`$ $`= \begin{bmatrix}0 & 0 & 0 & 1 \\ 0 & 0 & 2 & 1 \\ 0 & 3 & 1 & 1 \\ 4 & 1 & 1 & 1\end{bmatrix}.`$ **b)** Calculá su determinante.

<details>
<summary><b>Ver solución</b></summary>

**a)** Ponemos la identidad a la derecha y reducimos por filas hasta que aparezca a la izquierda:

$`\begin{bmatrix}0 & 0 & 0 & 1 & 1 & 0 & 0 & 0 \\ 0 & 0 & 2 & 1 & 0 & 1 & 0 & 0 \\ 0 & 3 & 1 & 1 & 0 & 0 & 1 & 0 \\ 4 & 1 & 1 & 1 & 0 & 0 & 0 & 1\end{bmatrix}`$

F₁ ↔ F₄:

$`\begin{bmatrix}4 & 1 & 1 & 1 & 0 & 0 & 0 & 1 \\ 0 & 0 & 2 & 1 & 0 & 1 & 0 & 0 \\ 0 & 3 & 1 & 1 & 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 & 1 & 0 & 0 & 0\end{bmatrix}`$

F₂ ↔ F₃:

$`\begin{bmatrix}4 & 1 & 1 & 1 & 0 & 0 & 0 & 1 \\ 0 & 3 & 1 & 1 & 0 & 0 & 1 & 0 \\ 0 & 0 & 2 & 1 & 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 & 1 & 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁ − F₄; F₂ → F₂ − F₄; F₃ → F₃ − F₄:

$`\begin{bmatrix}4 & 1 & 1 & 0 & -1 & 0 & 0 & 1 \\ 0 & 3 & 1 & 0 & -1 & 0 & 1 & 0 \\ 0 & 0 & 2 & 0 & -1 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 & 1 & 0 & 0 & 0\end{bmatrix}`$

F₁ → 2F₁ − F₃; F₂ → 2F₂ − F₃:

$`\begin{bmatrix}8 & 2 & 0 & 0 & -1 & -1 & 0 & 2 \\ 0 & 6 & 0 & 0 & -1 & -1 & 2 & 0 \\ 0 & 0 & 2 & 0 & -1 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 & 1 & 0 & 0 & 0\end{bmatrix}`$

F₁ → 3F₁ − F₂:

$`\begin{bmatrix}24 & 0 & 0 & 0 & -2 & -2 & -2 & 6 \\ 0 & 6 & 0 & 0 & -1 & -1 & 2 & 0 \\ 0 & 0 & 2 & 0 & -1 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 & 1 & 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁/24; F₂ → F₂/6; F₃ → F₃/2:

$`\begin{bmatrix}1 & 0 & 0 & 0 & - \frac{1}{12} & - \frac{1}{12} & - \frac{1}{12} & \frac{1}{4} \\ 0 & 1 & 0 & 0 & - \frac{1}{6} & - \frac{1}{6} & \frac{1}{3} & 0 \\ 0 & 0 & 1 & 0 & - \frac{1}{2} & \frac{1}{2} & 0 & 0 \\ 0 & 0 & 0 & 1 & 1 & 0 & 0 & 0\end{bmatrix}`$

**Inversa:** $`\begin{bmatrix}- \frac{1}{12} & - \frac{1}{12} & - \frac{1}{12} & \frac{1}{4} \\ - \frac{1}{6} & - \frac{1}{6} & \frac{1}{3} & 0 \\ - \frac{1}{2} & \frac{1}{2} & 0 & 0 \\ 1 & 0 & 0 & 0\end{bmatrix}`$

**b)** Desarrollamos por la primera fila, con signos alternados +, −, +, −. El único menor que cuenta es:

$`M_{14}`$ $`= \begin{vmatrix}0 & 0 & 2 \\ 0 & 3 & 1 \\ 4 & 1 & 1\end{vmatrix}`$ $`= -24`$

Entonces el determinante es $`-(-24) = 24.`$

</details>

---

### Ejercicio 2

**a)** Hallá los pares $`(\alpha,\beta)`$ para los que los planos $`x+2y+\alpha z=1`$ y $`2x+\alpha y+\beta z=3`$ se cortan en una recta, y los pares para los que son paralelos. **b)** Elegí un par del primer caso y hallá dos puntos de la recta.

<details>
<summary><b>Ver solución</b></summary>

**a)** Los planos son paralelos cuando sus normales son proporcionales: $`(2,\alpha,\beta)=2(1,2,\alpha).`$ De ahí sale $`\alpha=4`$ y $`\beta=2\alpha=8.`$

- **Paralelos** solo con $`(\alpha,\beta)=(4,8).`$ No coinciden, porque el doble de la primera ecuación daría 2 a la derecha y no 3.
- **Se cortan en una recta** con cualquier otro par.

**b)** Elegimos $`\alpha=\beta=0`$: queda $`x+2y=1;`$ $`2x=3.`$ Entonces $`x=\frac{3}{2},`$ $`y=-\frac{1}{4}`$ y $`z`$ es libre. Dos puntos son **(3/2, −1/4, 0)** y **(3/2, −1/4, 1)**.

</details>

---

### Ejercicio 3

Sea $`A`$ de $`3\times 3`$ en la que la fila 1 menos el doble de la fila 2 da la fila 3. Demostrá que no existe $`B`$ de $`3\times 2`$ tal que $`AB = \begin{bmatrix}2 & 4 \\ -1 & 2 \\ 5 & 7\end{bmatrix}.`$

<details>
<summary><b>Ver solución</b></summary>

Cada fila de $`AB`$ es la fila correspondiente de $`A`$ multiplicada por $`B.`$ Por eso las filas de $`AB`$ cumplen la misma relación: fila 1 − 2 · fila 2 = fila 3.

Pero $`(2,4)-2(-1,2)=(4,0),`$ y la tercera fila es $`(5,7).`$ No coinciden, así que **esa B no existe**.

</details>

---

### Ejercicio 4

Hallá el menor número natural $`n`$ tal que 26 divide a $`20n-8`$ y 29 divide a $`17n-5.`$

<details>
<summary><b>Ver solución</b></summary>

**Primera condición:** $`20n\equiv 8`$ (mód 26). Dividimos por 2: $`10n\equiv 4`$ (mód 13). Multiplicamos por 4, porque $`10\cdot 4=40\equiv 1`$ (mód 13): $`n\equiv 16\equiv 3`$ (mód 13).

**Segunda condición:** $`17n\equiv 5`$ (mód 29). Multiplicamos por 12, porque $`17\cdot 12=204\equiv 1`$ (mód 29): $`n\equiv 60\equiv 2`$ (mód 29).

**Las dos juntas:** escribimos $`n=3+13t`$ y reemplazamos: $`13t\equiv -1\equiv 28`$ (mód 29). Multiplicamos por 9, porque $`13\cdot 9=117\equiv 1`$ (mód 29): $`t\equiv 252\equiv 20`$ (mód 29). Entonces $`n=3+13\cdot 20.`$

**n = 263.** Control: $`20\cdot 263-8=5252=26\cdot 202`$ y $`17\cdot 263-5=4466=29\cdot 154.`$

</details>

---

### Ejercicio 5

Probá por inducción que 7 divide a $`3^{2n+2}-2^{n+1}`$ para todo $`n`$ natural.

<details>
<summary><b>Ver solución</b></summary>

Llamamos $`S_n=3^{2n+2}-2^{n+1}.`$

**Base.** $`S_0=9-2=7.`$ Si los naturales empiezan en 1: $`S_1=81-4=77=7\cdot 11.`$

**Paso inductivo.** Suponemos que $`S_n`$ es múltiplo de 7. Entonces:

$`S_{n+1}`$ $`=9\cdot 3^{2n+2}-2\cdot 2^{n+1}`$ $`=9S_n+7\cdot 2^{n+1}`$

Los dos términos son múltiplos de 7. **Vale para todo n.**

</details>
