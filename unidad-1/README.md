# Unidad 1 · Sistemas de ecuaciones lineales

[← Volver al índice](../README.md) · [Descargar en PDF](unidad-1.pdf)

Ejercicios 1.1 a 1.17 de la guía 2026. Intentá resolver cada uno antes de abrir la solución.

> Material de un estudiante, no oficial, elaborado con asistencia de IA. Las consignas están reformuladas. Puede tener errores.

---

## Lo que hay que saber

- **Matriz ampliada:** los coeficientes del sistema y, en la última columna, los términos independientes.
- **Operaciones por filas** (no cambian las soluciones): intercambiar dos filas, multiplicar una fila por un número distinto de cero y sumarle a una fila un múltiplo de otra. Escribimos F₂ → F₂ − 3F₁ para decir «a la fila 2 le resto tres veces la fila 1». Si en un paso hay varias operaciones, se hacen en orden, de izquierda a derecha.
- **Gauss** deja ceros debajo de cada pivote; **Gauss–Jordan** también deja ceros arriba y pivotes iguales a 1.
- **Rango:** cantidad de filas no nulas de la matriz escalonada.

Con $`n`$ incógnitas, matriz de coeficientes $`A`$ y matriz ampliada $`[A|b]`$:

| Tipo de sistema | Soluciones | Condición |
|---|---|---|
| Compatible determinado (**SCD**) | una sola | rango de A = rango de la ampliada = n |
| Compatible indeterminado (**SCI**) | infinitas | rango de A = rango de la ampliada, menor que n |
| Incompatible | ninguna | los rangos son distintos |

Un sistema **homogéneo** (todos los términos independientes son cero) siempre tiene al menos la solución nula, llamada trivial.

## Problemas básicos

### Ejercicio 1.1

¿La terna $`(8,1,2)`$ cumple la ecuación $`x+2y-3z=4`$?

<details>
<summary><b>Ver solución</b></summary>

Reemplazamos: $`8+2\cdot 1-3\cdot 2=4.`$ **Sí, es solución.**

</details>

---

### Ejercicio 1.2

¿Cuáles de estos vectores cumplen $`x_1+2x_2-4x_3+x_4=3`$? $`u=(3,2,1,0)`$ y $`v=(1,2,4,5).`$

<details>
<summary><b>Ver solución</b></summary>

Con $`u`$: $`3+4-4+0=3.`$ **Sí, es solución.**

Con $`v`$: $`1+4-16+5=-6\neq 3.`$ **No es solución.**

</details>

---

### Ejercicio 1.3

Hallá todas las soluciones de cada ecuación y mostrá tres de ellas.

**1)** $`2 x - 4 y = 0`$

**2)** $`3 x - \frac{1}{2} y = 9`$

**3)** $`x + y + z = 1`$

**4)** $`13 x_{1} - 26 x_{2} + 39 x_{3} = 13`$

<details>
<summary><b>Ver solución</b></summary>

**1)** Despejamos: $`x=2y,`$ con $`y`$ libre. Dándoles a las variables libres los valores 0, 1 y 2: (0, 0); (2, 1); (4, 2).

**2)** Despejamos: $`x=3+\frac{y}{6},`$ con $`y`$ libre. Dándoles a las variables libres los valores 0, 1 y 2: (3, 0); (19/6, 1); (10/3, 2).

**3)** Despejamos: $`x=1-y-z,`$ con $`y`$ y $`z`$ libres. Dándoles a las variables libres los valores 0, 1 y 2: (1, 0, 0); (−1, 1, 1); (−3, 2, 2).

**4)** Dividimos por 13: $`x_1-2x_2+3x_3=1.`$ Despejamos: $`x_1=1+2x_2-3x_3,`$ con $`x_2`$ y $`x_3`$ libres. Dándoles a las variables libres los valores 0, 1 y 2: (1, 0, 0); (0, 1, 1); (−1, 2, 2).

</details>

---

### Ejercicio 1.4

Escribí la matriz ampliada de cada sistema.

**a)** $`x_{1} - 2 x_{2} = 0;`$ $`3 x_{1} + 4 x_{2} = -1;`$ $`2 x_{1} - x_{2} = 3`$

**b)** $`x_{1} + x_{3} = 1;`$ $`-x_{1} + 2 x_{2} - x_{3} = 3`$

**c)** $`x_{1} + x_{3} = 1;`$ $`2 x_{2} - x_{3} + x_{5} = 2;`$ $`2 x_{3} + x_{4} = 3`$

**d)** $`x_{1} = 1;`$ $`x_{2} = 2`$

<details>
<summary><b>Ver solución</b></summary>

Cada ecuación es una fila. Si una incógnita no aparece, su coeficiente es 0.

**a)** $`\begin{bmatrix}1 & -2 & 0 \\ 3 & 4 & -1 \\ 2 & -1 & 3\end{bmatrix}`$

**b)** $`\begin{bmatrix}1 & 0 & 1 & 1 \\ -1 & 2 & -1 & 3\end{bmatrix}`$

**c)** $`\begin{bmatrix}1 & 0 & 1 & 0 & 0 & 1 \\ 0 & 2 & -1 & 0 & 1 & 2 \\ 0 & 0 & 2 & 1 & 0 & 3\end{bmatrix}`$

**d)** $`\begin{bmatrix}1 & 0 & 1 \\ 0 & 1 & 2\end{bmatrix}`$

</details>

---

### Ejercicio 1.5

Escribí un sistema que tenga cada una de estas matrices ampliadas.

**1)** $`\begin{bmatrix}1 & 0 & -1 & 2 \\ 2 & 1 & 1 & 3 \\ 0 & -1 & 2 & 4\end{bmatrix}`$

**2)** $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 1 & -1 & 1\end{bmatrix}`$

**3)** $`\begin{bmatrix}1 & 2 & 3 & 4 & 5 \\ 5 & 4 & 3 & 2 & 1\end{bmatrix}`$

**4)** $`\begin{bmatrix}1 & 0 & 0 & 0 & 1 \\ 0 & 1 & 0 & 0 & 2 \\ 0 & 0 & 1 & 0 & 3 \\ 0 & 0 & 0 & 1 & 4\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

La última columna son los términos independientes; cada una de las otras corresponde a una incógnita.

**1)** $`x_{1} - x_{3} = 2;`$ $`2 x_{1} + x_{2} + x_{3} = 3;`$ $`-x_{2} + 2 x_{3} = 4`$

**2)** $`x_{1} = 0;`$ $`x_{2} = 0;`$ $`x_{1} - x_{2} = 1`$

**3)** $`x_{1} + 2 x_{2} + 3 x_{3} + 4 x_{4} = 5;`$ $`5 x_{1} + 4 x_{2} + 3 x_{3} + 2 x_{4} = 1`$

**4)** $`x_{1} = 1;`$ $`x_{2} = 2;`$ $`x_{3} = 3;`$ $`x_{4} = 4`$

</details>

---

### Ejercicio 1.6

¿Cuáles de estas matrices están en forma escalonada por filas?

**1)** $`\begin{bmatrix}1 & 2 & 3 \\ 0 & 0 & 0 \\ 0 & 0 & 1\end{bmatrix}`$

**2)** $`\begin{bmatrix}1 & -7 & 5 & 5 \\ 0 & 1 & 3 & 2\end{bmatrix}`$

**3)** $`\begin{bmatrix}1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 0\end{bmatrix}`$

**4)** $`\begin{bmatrix}1 & 3 & 0 & 2 & 0 \\ 1 & 0 & 2 & 2 & 0 \\ 0 & 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 & 0\end{bmatrix}`$

**5)** $`\begin{bmatrix}2 & 3 & 4 \\ 0 & 1 & 2 \\ 0 & 0 & 3\end{bmatrix}`$

**6)** $`\begin{bmatrix}0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

Hay que mirar dos cosas: que las filas nulas estén al final y que cada pivote esté más a la derecha que el de la fila de arriba.

**1)** **No:** hay una fila nula arriba de una que no lo es.

**2)** **Sí:** los pivotes están en las columnas 1 y 2.

**3)** **Sí:** los pivotes avanzan y la fila nula está al final.

**4)** **No:** las dos primeras filas tienen el pivote en la columna 1.

**5)** **Sí:** los pivotes son 2, 1 y 3. Acá no pedimos que valgan 1; algunos libros sí lo exigen.

**6)** **Sí:** la matriz nula cumple las dos condiciones.

</details>

---

### Ejercicio 1.7

¿Cuáles de estas matrices están en forma escalonada **reducida** por filas?

**1)** $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1\end{bmatrix}`$

**2)** $`\begin{bmatrix}0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0\end{bmatrix}`$

**3)** $`\begin{bmatrix}1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 0\end{bmatrix}`$

**4)** $`\begin{bmatrix}1 & 2 & 0 & 3 & 0 \\ 0 & 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 & 0\end{bmatrix}`$

**5)** $`\begin{bmatrix}1 & 0 & 0 & 5 \\ 0 & 0 & 1 & 3 \\ 0 & 1 & 0 & 4\end{bmatrix}`$

**6)** $`\begin{bmatrix}1 & 0 & 3 & 1 \\ 0 & 1 & 2 & 4\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

Además de ser escalonada, cada pivote tiene que valer 1 y ser el único número distinto de cero de su columna.

**1)** **No:** hay una fila nula en el medio.

**2)** **No:** el pivote de la fila 2 está a la izquierda del de la fila 1.

**3)** **No:** arriba del pivote de la columna 2 hay un 1.

**4)** **Sí:** los pivotes están en las columnas 1, 3 y 5, valen 1 y están solos en su columna.

**5)** **No:** los pivotes están en las columnas 1, 3 y 2, desordenados.

**6)** **Sí:** los pivotes están en las columnas 1 y 2, valen 1 y están solos en su columna.

</details>

---

### Ejercicio 1.8

Resolvé cada sistema por Gauss o Gauss–Jordan y clasificalo según la cantidad de soluciones.

**1)** $`-6 x + 2 y = 2;`$ $`x + y = 5`$

**2)** $`2 x - y = 3;`$ $`4 x + 5 y = 7`$

**3)** $`-6 x + 2 y = 2;`$ $`-6 x - 4 y = -2`$

**4)** $`6 x + 2 y = 1;`$ $`3 x + y = 2`$

**5)** $`-x_{2} - x_{3} = 7;`$ $`x_{1} + x_{3} = 2;`$ $`3 x_{1} + 2 x_{2} = -5`$

**6)** $`x_{1} + x_{2} - x_{3} = 0;`$ $`2 x_{1} - 4 x_{2} + 3 x_{3} = 0;`$ $`-5 x_{1} + 13 x_{2} - 10 x_{3} = 0`$

**7)** $`x + 2 y = -3;`$ $`2 x + 3 y - 2 z = -10;`$ $`-x + 6 z = 9`$

**8)** $`x + 3 y - z = 4;`$ $`-2 x + y + 3 z = 9;`$ $`4 x + 2 y + z = 11`$

**9)** $`x + 2 y - z = 4;`$ $`2 x + 5 y + 2 z = 9;`$ $`x + 4 y + 7 z = 6`$

**10)** $`y - 2 z = -5;`$ $`2 x - y + z = -2;`$ $`4 x - y = -4`$

**11)** $`x + z = 0;`$ $`x + y - z = 0;`$ $`x - y + 3 z = 0`$

**12)** $`x_{1} + x_{2} + 2 x_{3} = 8;`$ $`-x_{1} - 2 x_{2} + 3 x_{3} = 1;`$ $`3 x_{1} - 7 x_{2} + 4 x_{3} = 10`$

**13)** $`2 x_{1} + 2 x_{2} + 2 x_{3} = 0;`$ $`-2 x_{1} + 5 x_{2} + 2 x_{3} = 0;`$ $`-7 x_{1} + 7 x_{2} + x_{3} = 0`$

**14)** $`x - y + 2 z - w = -1;`$ $`2 x + y - 2 z - 2 w = -2;`$ $`-x + 2 y - 4 z + w = 1;`$ $`3 x - 3 w = -3`$

**15)** $`2 x_{1} - 3 x_{2} = -2;`$ $`2 x_{1} + x_{2} = 1;`$ $`3 x_{1} + 2 x_{2} = 1`$

**16)** $`3 x_{1} + 2 x_{2} - x_{3} = -15;`$ $`5 x_{1} + 3 x_{2} + 2 x_{3} = 0;`$ $`3 x_{1} + x_{2} + 3 x_{3} = 11;`$ $`11 x_{1} + 7 x_{2} = -30`$

**17)** $`4 x_{1} - 8 x_{2} = 12;`$ $`3 x_{1} - 6 x_{2} = 9;`$ $`-2 x_{1} + 4 x_{2} = -6`$

**18)** $`5 x_{1} + 2 x_{2} + 6 x_{3} = 0;`$ $`-2 x_{1} + x_{2} + 3 x_{3} = 0`$

**19)** $`x_{1} - 2 x_{2} + x_{3} - 4 x_{4} = 1;`$ $`x_{1} + 3 x_{2} + 7 x_{3} + 2 x_{4} = 2;`$ $`x_{1} - 12 x_{2} - 11 x_{3} - 16 x_{4} = 5`$

<details>
<summary><b>Ver solución</b></summary>

#### Inciso 1

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}-6 & 2 & 2 \\ 1 & 1 & 5\end{bmatrix}`$

F₁ ↔ F₂; F₂ → F₂ + 6F₁:

$`\begin{bmatrix}1 & 1 & 5 \\ 0 & 8 & 32\end{bmatrix}`$

F₂ → F₂/8:

$`\begin{bmatrix}1 & 1 & 5 \\ 0 & 1 & 4\end{bmatrix}`$

F₁ → F₁ − F₂:

$`\begin{bmatrix}1 & 0 & 1 \\ 0 & 1 & 4\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`x = 1,\quad y = 4`$

**Verificación.** $`-6 \cdot 1 + 2 \cdot 4 = 2;`$ $`1 + 4 = 5.`$

#### Inciso 2

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}2 & -1 & 3 \\ 4 & 5 & 7\end{bmatrix}`$

F₂ → F₂ − 2F₁:

$`\begin{bmatrix}2 & -1 & 3 \\ 0 & 7 & 1\end{bmatrix}`$

F₁ → 7F₁ + F₂:

$`\begin{bmatrix}14 & 0 & 22 \\ 0 & 7 & 1\end{bmatrix}`$

F₁ → F₁/14; F₂ → F₂/7:

$`\begin{bmatrix}1 & 0 & \frac{11}{7} \\ 0 & 1 & \frac{1}{7}\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`x = \frac{11}{7},\quad y = \frac{1}{7}`$

**Verificación.** $`2 \cdot \frac{11}{7} - \frac{1}{7} = 3;`$ $`4 \cdot \frac{11}{7} + 5 \cdot \frac{1}{7} = 7.`$

#### Inciso 3

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}-6 & 2 & 2 \\ -6 & -4 & -2\end{bmatrix}`$

F₁ → F₁/(−2); F₂ → F₂ + 2F₁:

$`\begin{bmatrix}3 & -1 & -1 \\ 0 & -6 & -4\end{bmatrix}`$

F₂ → F₂/(−2):

$`\begin{bmatrix}3 & -1 & -1 \\ 0 & 3 & 2\end{bmatrix}`$

F₁ → 3F₁ + F₂:

$`\begin{bmatrix}9 & 0 & -1 \\ 0 & 3 & 2\end{bmatrix}`$

F₁ → F₁/9; F₂ → F₂/3:

$`\begin{bmatrix}1 & 0 & - \frac{1}{9} \\ 0 & 1 & \frac{2}{3}\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`x = - \frac{1}{9},\quad y = \frac{2}{3}`$

**Verificación.** $`-6 \cdot \left(- \frac{1}{9}\right) + 2 \cdot \frac{2}{3} = 2;`$ $`-6 \cdot \left(- \frac{1}{9}\right) - 4 \cdot \frac{2}{3} = -2.`$

#### Inciso 4

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}6 & 2 & 1 \\ 3 & 1 & 2\end{bmatrix}`$

F₂ → 2F₂ − F₁:

$`\begin{bmatrix}6 & 2 & 1 \\ 0 & 0 & 3\end{bmatrix}`$

La fila 2 dice $`0 = 3,`$ que es imposible. **Sistema incompatible: no tiene solución.**

#### Inciso 5

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}0 & -1 & -1 & 7 \\ 1 & 0 & 1 & 2 \\ 3 & 2 & 0 & -5\end{bmatrix}`$

F₁ ↔ F₂; F₃ → F₃ − 3F₁:

$`\begin{bmatrix}1 & 0 & 1 & 2 \\ 0 & -1 & -1 & 7 \\ 0 & 2 & -3 & -11\end{bmatrix}`$

F₂ → −F₂; F₃ → F₃ − 2F₂:

$`\begin{bmatrix}1 & 0 & 1 & 2 \\ 0 & 1 & 1 & -7 \\ 0 & 0 & -5 & 3\end{bmatrix}`$

F₃ → −F₃:

$`\begin{bmatrix}1 & 0 & 1 & 2 \\ 0 & 1 & 1 & -7 \\ 0 & 0 & 5 & -3\end{bmatrix}`$

F₁ → 5F₁ − F₃; F₂ → 5F₂ − F₃:

$`\begin{bmatrix}5 & 0 & 0 & 13 \\ 0 & 5 & 0 & -32 \\ 0 & 0 & 5 & -3\end{bmatrix}`$

F₁ → F₁/5; F₂ → F₂/5; F₃ → F₃/5:

$`\begin{bmatrix}1 & 0 & 0 & \frac{13}{5} \\ 0 & 1 & 0 & - \frac{32}{5} \\ 0 & 0 & 1 & - \frac{3}{5}\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`x_{1} = \frac{13}{5},\quad x_{2} = - \frac{32}{5},\quad x_{3} = - \frac{3}{5}`$

**Verificación.** $`-\left(- \frac{32}{5}\right) - \left(- \frac{3}{5}\right) = 7;`$ $`\frac{13}{5} + \left(- \frac{3}{5}\right) = 2;`$ $`3 \cdot \frac{13}{5} + 2 \cdot \left(- \frac{32}{5}\right) = -5.`$

#### Inciso 6

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 1 & -1 & 0 \\ 2 & -4 & 3 & 0 \\ -5 & 13 & -10 & 0\end{bmatrix}`$

F₂ → F₂ − 2F₁; F₃ → F₃ + 5F₁:

$`\begin{bmatrix}1 & 1 & -1 & 0 \\ 0 & -6 & 5 & 0 \\ 0 & 18 & -15 & 0\end{bmatrix}`$

F₂ → −F₂; F₃ → F₃ − 3F₂:

$`\begin{bmatrix}1 & 1 & -1 & 0 \\ 0 & 6 & -5 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → 6F₁ − F₂:

$`\begin{bmatrix}6 & 0 & -1 & 0 \\ 0 & 6 & -5 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁/6; F₂ → F₂/6:

$`\begin{bmatrix}1 & 0 & - \frac{1}{6} & 0 \\ 0 & 1 & - \frac{5}{6} & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

**Sistema compatible indeterminado (SCI): tiene infinitas soluciones.**

$`x_{1} = \frac{x_{3}}{6};`$ $`x_{2} = \frac{5 x_{3}}{6},`$ con $`x_{3}`$ libre.

#### Inciso 7

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 2 & 0 & -3 \\ 2 & 3 & -2 & -10 \\ -1 & 0 & 6 & 9\end{bmatrix}`$

F₂ → F₂ − 2F₁; F₃ → F₃ + F₁:

$`\begin{bmatrix}1 & 2 & 0 & -3 \\ 0 & -1 & -2 & -4 \\ 0 & 2 & 6 & 6\end{bmatrix}`$

F₂ → −F₂; F₃ → F₃ − 2F₂:

$`\begin{bmatrix}1 & 2 & 0 & -3 \\ 0 & 1 & 2 & 4 \\ 0 & 0 & 2 & -2\end{bmatrix}`$

F₃ → F₃/2:

$`\begin{bmatrix}1 & 2 & 0 & -3 \\ 0 & 1 & 2 & 4 \\ 0 & 0 & 1 & -1\end{bmatrix}`$

F₂ → F₂ − 2F₃:

$`\begin{bmatrix}1 & 2 & 0 & -3 \\ 0 & 1 & 0 & 6 \\ 0 & 0 & 1 & -1\end{bmatrix}`$

F₁ → F₁ − 2F₂:

$`\begin{bmatrix}1 & 0 & 0 & -15 \\ 0 & 1 & 0 & 6 \\ 0 & 0 & 1 & -1\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`x = -15,\quad y = 6,\quad z = -1`$

**Verificación.** $`\left(-15\right) + 2 \cdot 6 = -3;`$ $`2 \cdot \left(-15\right) + 3 \cdot 6 - 2 \cdot \left(-1\right) = -10;`$ $`-\left(-15\right) + 6 \cdot \left(-1\right) = 9.`$

#### Inciso 8

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 3 & -1 & 4 \\ -2 & 1 & 3 & 9 \\ 4 & 2 & 1 & 11\end{bmatrix}`$

F₂ → F₂ + 2F₁; F₃ → F₃ − 4F₁:

$`\begin{bmatrix}1 & 3 & -1 & 4 \\ 0 & 7 & 1 & 17 \\ 0 & -10 & 5 & -5\end{bmatrix}`$

F₃ → 7F₃ + 10F₂:

$`\begin{bmatrix}1 & 3 & -1 & 4 \\ 0 & 7 & 1 & 17 \\ 0 & 0 & 45 & 135\end{bmatrix}`$

F₃ → F₃/45:

$`\begin{bmatrix}1 & 3 & -1 & 4 \\ 0 & 7 & 1 & 17 \\ 0 & 0 & 1 & 3\end{bmatrix}`$

F₁ → F₁ + F₃; F₂ → F₂ − F₃:

$`\begin{bmatrix}1 & 3 & 0 & 7 \\ 0 & 7 & 0 & 14 \\ 0 & 0 & 1 & 3\end{bmatrix}`$

F₁ → 7F₁ − 3F₂:

$`\begin{bmatrix}7 & 0 & 0 & 7 \\ 0 & 7 & 0 & 14 \\ 0 & 0 & 1 & 3\end{bmatrix}`$

F₁ → F₁/7; F₂ → F₂/7:

$`\begin{bmatrix}1 & 0 & 0 & 1 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 3\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`x = 1,\quad y = 2,\quad z = 3`$

**Verificación.** $`1 + 3 \cdot 2 - 3 = 4;`$ $`-2 \cdot 1 + 2 + 3 \cdot 3 = 9;`$ $`4 \cdot 1 + 2 \cdot 2 + 3 = 11.`$

#### Inciso 9

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 2 & -1 & 4 \\ 2 & 5 & 2 & 9 \\ 1 & 4 & 7 & 6\end{bmatrix}`$

F₂ → F₂ − 2F₁; F₃ → F₃ − F₁:

$`\begin{bmatrix}1 & 2 & -1 & 4 \\ 0 & 1 & 4 & 1 \\ 0 & 2 & 8 & 2\end{bmatrix}`$

F₃ → F₃ − 2F₂:

$`\begin{bmatrix}1 & 2 & -1 & 4 \\ 0 & 1 & 4 & 1 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁ − 2F₂:

$`\begin{bmatrix}1 & 0 & -9 & 2 \\ 0 & 1 & 4 & 1 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

**Sistema compatible indeterminado (SCI): tiene infinitas soluciones.**

$`x = 9 z + 2;`$ $`y = 1 - 4 z,`$ con $`z`$ libre.

#### Inciso 10

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}0 & 1 & -2 & -5 \\ 2 & -1 & 1 & -2 \\ 4 & -1 & 0 & -4\end{bmatrix}`$

F₁ ↔ F₂; F₃ → F₃ − 2F₁:

$`\begin{bmatrix}2 & -1 & 1 & -2 \\ 0 & 1 & -2 & -5 \\ 0 & 1 & -2 & 0\end{bmatrix}`$

F₃ → F₃ − F₂:

$`\begin{bmatrix}2 & -1 & 1 & -2 \\ 0 & 1 & -2 & -5 \\ 0 & 0 & 0 & 5\end{bmatrix}`$

La fila 3 dice $`0 = 5,`$ que es imposible. **Sistema incompatible: no tiene solución.**

#### Inciso 11

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 0 & 1 & 0 \\ 1 & 1 & -1 & 0 \\ 1 & -1 & 3 & 0\end{bmatrix}`$

F₂ → F₂ − F₁; F₃ → F₃ − F₁:

$`\begin{bmatrix}1 & 0 & 1 & 0 \\ 0 & 1 & -2 & 0 \\ 0 & -1 & 2 & 0\end{bmatrix}`$

F₃ → F₃ + F₂:

$`\begin{bmatrix}1 & 0 & 1 & 0 \\ 0 & 1 & -2 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

**Sistema compatible indeterminado (SCI): tiene infinitas soluciones.**

$`x = - z;`$ $`y = 2 z,`$ con $`z`$ libre.

#### Inciso 12

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 1 & 2 & 8 \\ -1 & -2 & 3 & 1 \\ 3 & -7 & 4 & 10\end{bmatrix}`$

F₂ → F₂ + F₁; F₃ → F₃ − 3F₁:

$`\begin{bmatrix}1 & 1 & 2 & 8 \\ 0 & -1 & 5 & 9 \\ 0 & -10 & -2 & -14\end{bmatrix}`$

F₂ → −F₂; F₃ → F₃ + 10F₂:

$`\begin{bmatrix}1 & 1 & 2 & 8 \\ 0 & 1 & -5 & -9 \\ 0 & 0 & -52 & -104\end{bmatrix}`$

F₃ → F₃/(−52):

$`\begin{bmatrix}1 & 1 & 2 & 8 \\ 0 & 1 & -5 & -9 \\ 0 & 0 & 1 & 2\end{bmatrix}`$

F₁ → F₁ − 2F₃; F₂ → F₂ + 5F₃:

$`\begin{bmatrix}1 & 1 & 0 & 4 \\ 0 & 1 & 0 & 1 \\ 0 & 0 & 1 & 2\end{bmatrix}`$

F₁ → F₁ − F₂:

$`\begin{bmatrix}1 & 0 & 0 & 3 \\ 0 & 1 & 0 & 1 \\ 0 & 0 & 1 & 2\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`x_{1} = 3,\quad x_{2} = 1,\quad x_{3} = 2`$

**Verificación.** $`3 + 1 + 2 \cdot 2 = 8;`$ $`-3 - 2 \cdot 1 + 3 \cdot 2 = 1;`$ $`3 \cdot 3 - 7 \cdot 1 + 4 \cdot 2 = 10.`$

#### Inciso 13

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}2 & 2 & 2 & 0 \\ -2 & 5 & 2 & 0 \\ -7 & 7 & 1 & 0\end{bmatrix}`$

F₁ → F₁/2; F₂ → F₂ + 2F₁; F₃ → F₃ + 7F₁:

$`\begin{bmatrix}1 & 1 & 1 & 0 \\ 0 & 7 & 4 & 0 \\ 0 & 14 & 8 & 0\end{bmatrix}`$

F₃ → F₃ − 2F₂:

$`\begin{bmatrix}1 & 1 & 1 & 0 \\ 0 & 7 & 4 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → 7F₁ − F₂:

$`\begin{bmatrix}7 & 0 & 3 & 0 \\ 0 & 7 & 4 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁/7; F₂ → F₂/7:

$`\begin{bmatrix}1 & 0 & \frac{3}{7} & 0 \\ 0 & 1 & \frac{4}{7} & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

**Sistema compatible indeterminado (SCI): tiene infinitas soluciones.**

$`x_{1} = - \frac{3 x_{3}}{7};`$ $`x_{2} = - \frac{4 x_{3}}{7},`$ con $`x_{3}`$ libre.

#### Inciso 14

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & -1 & 2 & -1 & -1 \\ 2 & 1 & -2 & -2 & -2 \\ -1 & 2 & -4 & 1 & 1 \\ 3 & 0 & 0 & -3 & -3\end{bmatrix}`$

F₂ → F₂ − 2F₁; F₃ → F₃ + F₁; F₄ → F₄ − 3F₁:

$`\begin{bmatrix}1 & -1 & 2 & -1 & -1 \\ 0 & 3 & -6 & 0 & 0 \\ 0 & 1 & -2 & 0 & 0 \\ 0 & 3 & -6 & 0 & 0\end{bmatrix}`$

F₂ ↔ F₃; F₃ → F₃ − 3F₂; F₄ → F₄ − 3F₂:

$`\begin{bmatrix}1 & -1 & 2 & -1 & -1 \\ 0 & 1 & -2 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁ + F₂:

$`\begin{bmatrix}1 & 0 & 0 & -1 & -1 \\ 0 & 1 & -2 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0\end{bmatrix}`$

**Sistema compatible indeterminado (SCI): tiene infinitas soluciones.**

$`x = w - 1;`$ $`y = 2 z,`$ con $`z`$ y $`w`$ libres.

#### Inciso 15

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}2 & -3 & -2 \\ 2 & 1 & 1 \\ 3 & 2 & 1\end{bmatrix}`$

F₂ → F₂ − F₁; F₃ → 2F₃ − 3F₁:

$`\begin{bmatrix}2 & -3 & -2 \\ 0 & 4 & 3 \\ 0 & 13 & 8\end{bmatrix}`$

F₃ → 4F₃ − 13F₂:

$`\begin{bmatrix}2 & -3 & -2 \\ 0 & 4 & 3 \\ 0 & 0 & -7\end{bmatrix}`$

La fila 3 dice $`0 = -7,`$ que es imposible. **Sistema incompatible: no tiene solución.**

#### Inciso 16

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}3 & 2 & -1 & -15 \\ 5 & 3 & 2 & 0 \\ 3 & 1 & 3 & 11 \\ 11 & 7 & 0 & -30\end{bmatrix}`$

F₂ → 3F₂ − 5F₁; F₃ → F₃ − F₁; F₄ → 3F₄ − 11F₁:

$`\begin{bmatrix}3 & 2 & -1 & -15 \\ 0 & -1 & 11 & 75 \\ 0 & -1 & 4 & 26 \\ 0 & -1 & 11 & 75\end{bmatrix}`$

F₂ → −F₂; F₃ → F₃ + F₂; F₄ → F₄ + F₂:

$`\begin{bmatrix}3 & 2 & -1 & -15 \\ 0 & 1 & -11 & -75 \\ 0 & 0 & -7 & -49 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₃ → F₃/(−7):

$`\begin{bmatrix}3 & 2 & -1 & -15 \\ 0 & 1 & -11 & -75 \\ 0 & 0 & 1 & 7 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁ + F₃; F₂ → F₂ + 11F₃:

$`\begin{bmatrix}3 & 2 & 0 & -8 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 7 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁ − 2F₂:

$`\begin{bmatrix}3 & 0 & 0 & -12 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 7 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁/3:

$`\begin{bmatrix}1 & 0 & 0 & -4 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 7 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`x_{1} = -4,\quad x_{2} = 2,\quad x_{3} = 7`$

**Verificación.** $`3 \cdot \left(-4\right) + 2 \cdot 2 - 7 = -15;`$ $`5 \cdot \left(-4\right) + 3 \cdot 2 + 2 \cdot 7 = 0;`$ $`3 \cdot \left(-4\right) + 2 + 3 \cdot 7 = 11;`$ $`11 \cdot \left(-4\right) + 7 \cdot 2 = -30.`$

#### Inciso 17

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}4 & -8 & 12 \\ 3 & -6 & 9 \\ -2 & 4 & -6\end{bmatrix}`$

F₁ → F₁/4; F₂ → F₂ − 3F₁; F₃ → F₃ + 2F₁:

$`\begin{bmatrix}1 & -2 & 3 \\ 0 & 0 & 0 \\ 0 & 0 & 0\end{bmatrix}`$

**Sistema compatible indeterminado (SCI): tiene infinitas soluciones.**

$`x_{1} = 2 x_{2} + 3,`$ con $`x_{2}`$ libre.

#### Inciso 18

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}5 & 2 & 6 & 0 \\ -2 & 1 & 3 & 0\end{bmatrix}`$

F₂ → 5F₂ + 2F₁:

$`\begin{bmatrix}5 & 2 & 6 & 0 \\ 0 & 9 & 27 & 0\end{bmatrix}`$

F₂ → F₂/9:

$`\begin{bmatrix}5 & 2 & 6 & 0 \\ 0 & 1 & 3 & 0\end{bmatrix}`$

F₁ → F₁ − 2F₂:

$`\begin{bmatrix}5 & 0 & 0 & 0 \\ 0 & 1 & 3 & 0\end{bmatrix}`$

F₁ → F₁/5:

$`\begin{bmatrix}1 & 0 & 0 & 0 \\ 0 & 1 & 3 & 0\end{bmatrix}`$

**Sistema compatible indeterminado (SCI): tiene infinitas soluciones.**

$`x_{1} = 0;`$ $`x_{2} = - 3 x_{3},`$ con $`x_{3}`$ libre.

#### Inciso 19

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & -2 & 1 & -4 & 1 \\ 1 & 3 & 7 & 2 & 2 \\ 1 & -12 & -11 & -16 & 5\end{bmatrix}`$

F₂ → F₂ − F₁; F₃ → F₃ − F₁:

$`\begin{bmatrix}1 & -2 & 1 & -4 & 1 \\ 0 & 5 & 6 & 6 & 1 \\ 0 & -10 & -12 & -12 & 4\end{bmatrix}`$

F₃ → F₃ + 2F₂:

$`\begin{bmatrix}1 & -2 & 1 & -4 & 1 \\ 0 & 5 & 6 & 6 & 1 \\ 0 & 0 & 0 & 0 & 6\end{bmatrix}`$

La fila 3 dice $`0 = 6,`$ que es imposible. **Sistema incompatible: no tiene solución.**

</details>

---

### Ejercicio 1.9

Planteá un sistema para cada situación y resolvelo por Gauss o Gauss–Jordan.

**1)** 5 gaseosas y 4 aguas cuestan 705 pesos; 4 gaseosas y 6 aguas, 760 pesos. ¿Cuánto cuesta cada una?

**2)** Un hotel tiene 50 habitaciones, dobles (dos camas) y simples (una cama), y 87 camas en total. ¿Cuántas hay de cada tipo?

**3)** Entre conejos y gallinas se cuentan 61 cabezas y 196 patas. ¿Cuántos animales hay de cada especie?

**4)** Una empresa tiene 60 camiones. Cada día, los grandes llevan 15 toneladas y hacen 400 km; los medianos, 10 toneladas y 300 km; los chicos, 5 toneladas y 100 km. Entre todos llevan 475 toneladas y hacen 12 500 km por día. ¿Cuántos hay de cada modelo?

**5)** Se pagan 156 pesos por 24 litros de vino, 6 kg de jamón y 12 litros de aceite. El litro de aceite vale el triple que el de vino, y el kilo de jamón vale lo mismo que 4 litros de aceite más 4 de vino. ¿Cuánto cuesta cada producto?

**6)** En un grupo de 30 personas, hombres y mujeres juntos son el doble que los niños. Además, los hombres más el triple de las mujeres superan en 20 al doble de los niños. ¿Cuántos hay de cada uno?

<details>
<summary><b>Ver solución</b></summary>

#### 1) Gaseosas y aguas

Llamamos $`x`$ al precio de una gaseosa e $`y`$ al de un agua, en pesos. El sistema es:

$`5 x + 4 y = 705;`$ $`4 x + 6 y = 760`$

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}5 & 4 & 705 \\ 4 & 6 & 760\end{bmatrix}`$

F₂ → 5F₂ − 4F₁:

$`\begin{bmatrix}5 & 4 & 705 \\ 0 & 14 & 980\end{bmatrix}`$

F₂ → F₂/14:

$`\begin{bmatrix}5 & 4 & 705 \\ 0 & 1 & 70\end{bmatrix}`$

F₁ → F₁ − 4F₂:

$`\begin{bmatrix}5 & 0 & 425 \\ 0 & 1 & 70\end{bmatrix}`$

F₁ → F₁/5:

$`\begin{bmatrix}1 & 0 & 85 \\ 0 & 1 & 70\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`x = 85,\quad y = 70`$

**Verificación.** $`5 \cdot 85 + 4 \cdot 70 = 705;`$ $`4 \cdot 85 + 6 \cdot 70 = 760.`$

Cada gaseosa costaba **85 pesos** y cada agua, **70 pesos**.

#### 2) Habitaciones

Llamamos $`x`$ a la cantidad de habitaciones dobles e $`y`$ a la de simples. El sistema es:

$`x + y = 50;`$ $`2 x + y = 87`$

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 1 & 50 \\ 2 & 1 & 87\end{bmatrix}`$

F₂ → F₂ − 2F₁:

$`\begin{bmatrix}1 & 1 & 50 \\ 0 & -1 & -13\end{bmatrix}`$

F₂ → −F₂:

$`\begin{bmatrix}1 & 1 & 50 \\ 0 & 1 & 13\end{bmatrix}`$

F₁ → F₁ − F₂:

$`\begin{bmatrix}1 & 0 & 37 \\ 0 & 1 & 13\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`x = 37,\quad y = 13`$

**Verificación.** $`37 + 13 = 50;`$ $`2 \cdot 37 + 13 = 87.`$

Hay **37 habitaciones dobles y 13 simples**.

#### 3) Conejos y gallinas

Llamamos $`x`$ a la cantidad de conejos (4 patas) e $`y`$ a la de gallinas (2 patas). El sistema es:

$`x + y = 61;`$ $`4 x + 2 y = 196`$

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 1 & 61 \\ 4 & 2 & 196\end{bmatrix}`$

F₂ → F₂ − 4F₁:

$`\begin{bmatrix}1 & 1 & 61 \\ 0 & -2 & -48\end{bmatrix}`$

F₂ → F₂/(−2):

$`\begin{bmatrix}1 & 1 & 61 \\ 0 & 1 & 24\end{bmatrix}`$

F₁ → F₁ − F₂:

$`\begin{bmatrix}1 & 0 & 37 \\ 0 & 1 & 24\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`x = 37,\quad y = 24`$

**Verificación.** $`37 + 24 = 61;`$ $`4 \cdot 37 + 2 \cdot 24 = 196.`$

Hay **37 conejos y 24 gallinas**.

#### 4) Camiones

Llamamos $`x,`$ $`y,`$ $`z`$ a la cantidad de camiones grandes, medianos y chicos. Usamos toneladas para la carga. El sistema es:

$`x + y + z = 60;`$ $`15 x + 10 y + 5 z = 475;`$ $`400 x + 300 y + 100 z = 12500`$

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 1 & 1 & 60 \\ 15 & 10 & 5 & 475 \\ 400 & 300 & 100 & 12500\end{bmatrix}`$

F₂ → F₂ − 15F₁; F₃ → F₃ − 400F₁:

$`\begin{bmatrix}1 & 1 & 1 & 60 \\ 0 & -5 & -10 & -425 \\ 0 & -100 & -300 & -11500\end{bmatrix}`$

F₂ → F₂/(−5); F₃ → F₃ + 100F₂:

$`\begin{bmatrix}1 & 1 & 1 & 60 \\ 0 & 1 & 2 & 85 \\ 0 & 0 & -100 & -3000\end{bmatrix}`$

F₃ → F₃/(−100):

$`\begin{bmatrix}1 & 1 & 1 & 60 \\ 0 & 1 & 2 & 85 \\ 0 & 0 & 1 & 30\end{bmatrix}`$

F₁ → F₁ − F₃; F₂ → F₂ − 2F₃:

$`\begin{bmatrix}1 & 1 & 0 & 30 \\ 0 & 1 & 0 & 25 \\ 0 & 0 & 1 & 30\end{bmatrix}`$

F₁ → F₁ − F₂:

$`\begin{bmatrix}1 & 0 & 0 & 5 \\ 0 & 1 & 0 & 25 \\ 0 & 0 & 1 & 30\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`x = 5,\quad y = 25,\quad z = 30`$

**Verificación.** $`5 + 25 + 30 = 60;`$ $`15 \cdot 5 + 10 \cdot 25 + 5 \cdot 30 = 475;`$ $`400 \cdot 5 + 300 \cdot 25 + 100 \cdot 30 = 12500.`$

La empresa tiene **5 camiones grandes, 25 medianos y 30 chicos**.

#### 5) Supermercado

Llamamos $`x`$ al precio del litro de vino, $`y`$ al del kilo de jamón y $`z`$ al del litro de aceite. Pasamos todas las incógnitas al primer miembro. El sistema es:

$`24 x + 6 y + 12 z = 156;`$ $`-3 x + z = 0;`$ $`-4 x + y - 4 z = 0`$

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}24 & 6 & 12 & 156 \\ -3 & 0 & 1 & 0 \\ -4 & 1 & -4 & 0\end{bmatrix}`$

F₁ → F₁/6; F₂ → 4F₂ + 3F₁; F₃ → F₃ + F₁:

$`\begin{bmatrix}4 & 1 & 2 & 26 \\ 0 & 3 & 10 & 78 \\ 0 & 2 & -2 & 26\end{bmatrix}`$

F₃ → 3F₃ − 2F₂:

$`\begin{bmatrix}4 & 1 & 2 & 26 \\ 0 & 3 & 10 & 78 \\ 0 & 0 & -26 & -78\end{bmatrix}`$

F₃ → F₃/(−26):

$`\begin{bmatrix}4 & 1 & 2 & 26 \\ 0 & 3 & 10 & 78 \\ 0 & 0 & 1 & 3\end{bmatrix}`$

F₁ → F₁ − 2F₃; F₂ → F₂ − 10F₃:

$`\begin{bmatrix}4 & 1 & 0 & 20 \\ 0 & 3 & 0 & 48 \\ 0 & 0 & 1 & 3\end{bmatrix}`$

F₁ → 3F₁ − F₂:

$`\begin{bmatrix}12 & 0 & 0 & 12 \\ 0 & 3 & 0 & 48 \\ 0 & 0 & 1 & 3\end{bmatrix}`$

F₁ → F₁/12; F₂ → F₂/3:

$`\begin{bmatrix}1 & 0 & 0 & 1 \\ 0 & 1 & 0 & 16 \\ 0 & 0 & 1 & 3\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`x = 1,\quad y = 16,\quad z = 3`$

**Verificación.** $`24 \cdot 1 + 6 \cdot 16 + 12 \cdot 3 = 156;`$ $`-3 \cdot 1 + 3 = 0;`$ $`-4 \cdot 1 + 16 - 4 \cdot 3 = 0.`$

El litro de vino cuesta **1 peso**; el kilo de jamón, **16 pesos**; y el litro de aceite, **3 pesos**.

#### 6) Personas

Llamamos $`x,`$ $`y,`$ $`z`$ a la cantidad de hombres, mujeres y niños. El sistema es:

$`x + y + z = 30;`$ $`x + y - 2 z = 0;`$ $`x + 3 y - 2 z = 20`$

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 1 & 1 & 30 \\ 1 & 1 & -2 & 0 \\ 1 & 3 & -2 & 20\end{bmatrix}`$

F₂ → F₂ − F₁; F₃ → F₃ − F₁:

$`\begin{bmatrix}1 & 1 & 1 & 30 \\ 0 & 0 & -3 & -30 \\ 0 & 2 & -3 & -10\end{bmatrix}`$

F₂ ↔ F₃:

$`\begin{bmatrix}1 & 1 & 1 & 30 \\ 0 & 2 & -3 & -10 \\ 0 & 0 & -3 & -30\end{bmatrix}`$

F₃ → F₃/(−3):

$`\begin{bmatrix}1 & 1 & 1 & 30 \\ 0 & 2 & -3 & -10 \\ 0 & 0 & 1 & 10\end{bmatrix}`$

F₁ → F₁ − F₃; F₂ → F₂ + 3F₃:

$`\begin{bmatrix}1 & 1 & 0 & 20 \\ 0 & 2 & 0 & 20 \\ 0 & 0 & 1 & 10\end{bmatrix}`$

F₁ → 2F₁ − F₂:

$`\begin{bmatrix}2 & 0 & 0 & 20 \\ 0 & 2 & 0 & 20 \\ 0 & 0 & 1 & 10\end{bmatrix}`$

F₁ → F₁/2; F₂ → F₂/2:

$`\begin{bmatrix}1 & 0 & 0 & 10 \\ 0 & 1 & 0 & 10 \\ 0 & 0 & 1 & 10\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`x = 10,\quad y = 10,\quad z = 10`$

**Verificación.** $`10 + 10 + 10 = 30;`$ $`10 + 10 - 2 \cdot 10 = 0;`$ $`10 + 3 \cdot 10 - 2 \cdot 10 = 20.`$

Hay **10 hombres, 10 mujeres y 10 niños**.

</details>

---

### Ejercicio 1.10

Sin resolverlos, decidí cuáles de estos sistemas homogéneos tienen soluciones no triviales (distintas de la nula).

**1)** $`x_{1} + 3 x_{2} + 5 x_{3} + x_{4} = 0;`$ $`4 x_{1} - 7 x_{2} - 3 x_{3} - x_{4} = 0;`$ $`3 x_{1} + 2 x_{2} + 7 x_{3} + 8 x_{4} = 0`$

**2)** $`x_{1} + 2 x_{2} + 3 x_{3} = 0;`$ $`x_{2} + 4 x_{3} = 0;`$ $`5 x_{3} = 0`$

**3)** $`a_{11} x_{1} + a_{12} x_{2} + a_{13} x_{3} = 0;`$ $`a_{21} x_{1} + a_{22} x_{2} + a_{23} x_{3} = 0`$

**4)** $`x_{1} + x_{2} = 0;`$ $`2 x_{1} + 2 x_{2} = 0`$

<details>
<summary><b>Ver solución</b></summary>

Un sistema homogéneo tiene soluciones no triviales cuando queda al menos una variable libre, es decir, cuando el rango es menor que la cantidad de incógnitas.

**1)** **Sí:** hay 3 ecuaciones y 4 incógnitas, así que el rango es como mucho 3 y sobra una variable.

**2)** **No:** ya está escalonado y tiene un pivote por incógnita. La última ecuación da $`x_3=0,`$ y subiendo se anulan las demás.

**3)** **Sí:** hay 2 ecuaciones y 3 incógnitas, cualesquiera sean los coeficientes.

**4)** **Sí:** la segunda ecuación es el doble de la primera, así que el rango es 1 y hay 2 incógnitas.

</details>

---

### Ejercicio 1.11

Resolvé estos sistemas homogéneos.

**1)** $`2 x_{1} + x_{2} + 3 x_{3} = 0;`$ $`x_{1} + 2 x_{2} = 0;`$ $`x_{2} + x_{3} = 0`$

**2)** $`3 x_{1} + x_{2} + x_{3} + x_{4} = 0;`$ $`5 x_{1} - x_{2} + x_{3} - x_{4} = 0`$

**3)** $`2 x_{1} - 4 x_{2} + x_{3} + x_{4} = 0;`$ $`x_{1} - 5 x_{2} + 2 x_{3} = 0;`$ $`-2 x_{2} - 2 x_{3} - x_{4} = 0;`$ $`x_{1} + 3 x_{2} + x_{4} = 0;`$ $`x_{1} - 2 x_{2} - x_{3} + x_{4} = 0`$

**4)** $`x + 6 y - 2 z = 0;`$ $`2 x - 4 y + z = 0`$

<details>
<summary><b>Ver solución</b></summary>

#### Inciso 1

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}2 & 1 & 3 & 0 \\ 1 & 2 & 0 & 0 \\ 0 & 1 & 1 & 0\end{bmatrix}`$

F₁ ↔ F₂; F₂ → F₂ − 2F₁:

$`\begin{bmatrix}1 & 2 & 0 & 0 \\ 0 & -3 & 3 & 0 \\ 0 & 1 & 1 & 0\end{bmatrix}`$

F₂ ↔ F₃; F₃ → F₃ + 3F₂:

$`\begin{bmatrix}1 & 2 & 0 & 0 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 6 & 0\end{bmatrix}`$

F₃ → F₃/6:

$`\begin{bmatrix}1 & 2 & 0 & 0 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 1 & 0\end{bmatrix}`$

F₂ → F₂ − F₃:

$`\begin{bmatrix}1 & 2 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0\end{bmatrix}`$

F₁ → F₁ − 2F₂:

$`\begin{bmatrix}1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`x_{1} = 0,\quad x_{2} = 0,\quad x_{3} = 0`$

#### Inciso 2

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}3 & 1 & 1 & 1 & 0 \\ 5 & -1 & 1 & -1 & 0\end{bmatrix}`$

F₂ → 3F₂ − 5F₁:

$`\begin{bmatrix}3 & 1 & 1 & 1 & 0 \\ 0 & -8 & -2 & -8 & 0\end{bmatrix}`$

F₂ → F₂/(−2):

$`\begin{bmatrix}3 & 1 & 1 & 1 & 0 \\ 0 & 4 & 1 & 4 & 0\end{bmatrix}`$

F₁ → 4F₁ − F₂:

$`\begin{bmatrix}12 & 0 & 3 & 0 & 0 \\ 0 & 4 & 1 & 4 & 0\end{bmatrix}`$

F₁ → F₁/12; F₂ → F₂/4:

$`\begin{bmatrix}1 & 0 & \frac{1}{4} & 0 & 0 \\ 0 & 1 & \frac{1}{4} & 1 & 0\end{bmatrix}`$

**Sistema compatible indeterminado (SCI): tiene infinitas soluciones.**

$`x_{1} = - \frac{x_{3}}{4};`$ $`x_{2} = - \frac{x_{3}}{4} - x_{4},`$ con $`x_{3}`$ y $`x_{4}`$ libres.

#### Inciso 3

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}2 & -4 & 1 & 1 & 0 \\ 1 & -5 & 2 & 0 & 0 \\ 0 & -2 & -2 & -1 & 0 \\ 1 & 3 & 0 & 1 & 0 \\ 1 & -2 & -1 & 1 & 0\end{bmatrix}`$

F₁ ↔ F₂; F₂ → F₂ − 2F₁; F₄ → F₄ − F₁; F₅ → F₅ − F₁:

$`\begin{bmatrix}1 & -5 & 2 & 0 & 0 \\ 0 & 6 & -3 & 1 & 0 \\ 0 & -2 & -2 & -1 & 0 \\ 0 & 8 & -2 & 1 & 0 \\ 0 & 3 & -3 & 1 & 0\end{bmatrix}`$

F₃ → 3F₃ + F₂; F₄ → 3F₄ − 4F₂; F₅ → 2F₅ − F₂:

$`\begin{bmatrix}1 & -5 & 2 & 0 & 0 \\ 0 & 6 & -3 & 1 & 0 \\ 0 & 0 & -9 & -2 & 0 \\ 0 & 0 & 6 & -1 & 0 \\ 0 & 0 & -3 & 1 & 0\end{bmatrix}`$

F₃ → −F₃; F₄ → 3F₄ − 2F₃; F₅ → 3F₅ + F₃:

$`\begin{bmatrix}1 & -5 & 2 & 0 & 0 \\ 0 & 6 & -3 & 1 & 0 \\ 0 & 0 & 9 & 2 & 0 \\ 0 & 0 & 0 & -7 & 0 \\ 0 & 0 & 0 & 5 & 0\end{bmatrix}`$

F₄ → F₄/(−7); F₅ → F₅ − 5F₄:

$`\begin{bmatrix}1 & -5 & 2 & 0 & 0 \\ 0 & 6 & -3 & 1 & 0 \\ 0 & 0 & 9 & 2 & 0 \\ 0 & 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 & 0\end{bmatrix}`$

F₂ → F₂ − F₄; F₃ → F₃ − 2F₄:

$`\begin{bmatrix}1 & -5 & 2 & 0 & 0 \\ 0 & 6 & -3 & 0 & 0 \\ 0 & 0 & 9 & 0 & 0 \\ 0 & 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → 9F₁ − 2F₃; F₂ → 3F₂ + F₃:

$`\begin{bmatrix}9 & -45 & 0 & 0 & 0 \\ 0 & 18 & 0 & 0 & 0 \\ 0 & 0 & 9 & 0 & 0 \\ 0 & 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → 2F₁ + 5F₂:

$`\begin{bmatrix}18 & 0 & 0 & 0 & 0 \\ 0 & 18 & 0 & 0 & 0 \\ 0 & 0 & 9 & 0 & 0 \\ 0 & 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁/18; F₂ → F₂/18; F₃ → F₃/9:

$`\begin{bmatrix}1 & 0 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 & 0\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`x_{1} = 0,\quad x_{2} = 0,\quad x_{3} = 0,\quad x_{4} = 0`$

#### Inciso 4

Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 6 & -2 & 0 \\ 2 & -4 & 1 & 0\end{bmatrix}`$

F₂ → F₂ − 2F₁:

$`\begin{bmatrix}1 & 6 & -2 & 0 \\ 0 & -16 & 5 & 0\end{bmatrix}`$

F₂ → −F₂:

$`\begin{bmatrix}1 & 6 & -2 & 0 \\ 0 & 16 & -5 & 0\end{bmatrix}`$

F₁ → 8F₁ − 3F₂:

$`\begin{bmatrix}8 & 0 & -1 & 0 \\ 0 & 16 & -5 & 0\end{bmatrix}`$

F₁ → F₁/8; F₂ → F₂/16:

$`\begin{bmatrix}1 & 0 & - \frac{1}{8} & 0 \\ 0 & 1 & - \frac{5}{16} & 0\end{bmatrix}`$

**Sistema compatible indeterminado (SCI): tiene infinitas soluciones.**

$`x = \frac{z}{8};`$ $`y = \frac{5 z}{16},`$ con $`z`$ libre.

</details>

---

## Problemas avanzados

Cuando hay un parámetro, hay que estudiar aparte los valores que anulan un pivote.

### Ejercicio 1.12

Se sabe que $`\left(\frac{5}{2},-1,\frac{5}{2}\right)`$ es solución del sistema

$`x+y-z=-1;`$ $`-\alpha x-(\alpha+1)y+(\alpha+2)z=8;`$ $`-x-y+3z=6`$

**1)** Hallá $`\alpha.`$ **2)** Decidí si esa es la única solución.

<details>
<summary><b>Ver solución</b></summary>

**1)** Reemplazamos la solución en la segunda ecuación:

$`-\frac{5}{2}\alpha+(\alpha+1)+\frac{5}{2}(\alpha+2)=8`$

Queda $`\alpha+6=8,`$ entonces **α = 2**.

**2)** Con α = 2 resolvemos el sistema. Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 1 & -1 & -1 \\ -2 & -3 & 4 & 8 \\ -1 & -1 & 3 & 6\end{bmatrix}`$

F₂ → F₂ + 2F₁; F₃ → F₃ + F₁:

$`\begin{bmatrix}1 & 1 & -1 & -1 \\ 0 & -1 & 2 & 6 \\ 0 & 0 & 2 & 5\end{bmatrix}`$

F₂ → −F₂:

$`\begin{bmatrix}1 & 1 & -1 & -1 \\ 0 & 1 & -2 & -6 \\ 0 & 0 & 2 & 5\end{bmatrix}`$

F₁ → 2F₁ + F₃; F₂ → F₂ + F₃:

$`\begin{bmatrix}2 & 2 & 0 & 3 \\ 0 & 1 & 0 & -1 \\ 0 & 0 & 2 & 5\end{bmatrix}`$

F₁ → F₁ − 2F₂:

$`\begin{bmatrix}2 & 0 & 0 & 5 \\ 0 & 1 & 0 & -1 \\ 0 & 0 & 2 & 5\end{bmatrix}`$

F₁ → F₁/2; F₃ → F₃/2:

$`\begin{bmatrix}1 & 0 & 0 & \frac{5}{2} \\ 0 & 1 & 0 & -1 \\ 0 & 0 & 1 & \frac{5}{2}\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`x = \frac{5}{2},\quad y = -1,\quad z = \frac{5}{2}`$

Entonces **sí, es la única solución**.

</details>

---

### Ejercicio 1.13

Dado el sistema $`2kx-3y+z=7;`$ $`-x+ky-3z=0;`$ $`9x+2y-2z=7`$:

**1)** Hallá $`k`$ sabiendo que $`(1,2,3)`$ es solución. **2)** Resolvelo para $`k=2.`$

<details>
<summary><b>Ver solución</b></summary>

**1)** Reemplazamos en la primera ecuación: $`2k-6+3=7,`$ entonces **k = 5**. Con ese valor también se cumplen las otras dos: $`-1+10-9=0`$ y $`9+4-6=7.`$

**2)** Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}4 & -3 & 1 & 7 \\ -1 & 2 & -3 & 0 \\ 9 & 2 & -2 & 7\end{bmatrix}`$

F₁ ↔ F₂; F₁ → −F₁; F₂ → F₂ − 4F₁; F₃ → F₃ − 9F₁:

$`\begin{bmatrix}1 & -2 & 3 & 0 \\ 0 & 5 & -11 & 7 \\ 0 & 20 & -29 & 7\end{bmatrix}`$

F₃ → F₃ − 4F₂:

$`\begin{bmatrix}1 & -2 & 3 & 0 \\ 0 & 5 & -11 & 7 \\ 0 & 0 & 15 & -21\end{bmatrix}`$

F₃ → F₃/3:

$`\begin{bmatrix}1 & -2 & 3 & 0 \\ 0 & 5 & -11 & 7 \\ 0 & 0 & 5 & -7\end{bmatrix}`$

F₁ → 5F₁ − 3F₃; F₂ → 5F₂ + 11F₃:

$`\begin{bmatrix}5 & -10 & 0 & 21 \\ 0 & 25 & 0 & -42 \\ 0 & 0 & 5 & -7\end{bmatrix}`$

F₁ → 5F₁ + 2F₂:

$`\begin{bmatrix}25 & 0 & 0 & 21 \\ 0 & 25 & 0 & -42 \\ 0 & 0 & 5 & -7\end{bmatrix}`$

F₁ → F₁/25; F₂ → F₂/25; F₃ → F₃/5:

$`\begin{bmatrix}1 & 0 & 0 & \frac{21}{25} \\ 0 & 1 & 0 & - \frac{42}{25} \\ 0 & 0 & 1 & - \frac{7}{5}\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`x = \frac{21}{25},\quad y = - \frac{42}{25},\quad z = - \frac{7}{5}`$

**Verificación.** $`4 \cdot \frac{21}{25} - 3 \cdot \left(- \frac{42}{25}\right) + \left(- \frac{7}{5}\right) = 7;`$ $`-\frac{21}{25} + 2 \cdot \left(- \frac{42}{25}\right) - 3 \cdot \left(- \frac{7}{5}\right) = 0;`$ $`9 \cdot \frac{21}{25} + 2 \cdot \left(- \frac{42}{25}\right) - 2 \cdot \left(- \frac{7}{5}\right) = 7.`$

</details>

---

### Ejercicio 1.14

Para el sistema $`-2x+3y+5z=2;`$ $`4x-2y-8z=2;`$ $`2x-y+kz=-1,`$ hallá los valores de $`k`$ que lo hacen:

**1)** compatible determinado; **2)** compatible indeterminado; **3)** incompatible.

<details>
<summary><b>Ver solución</b></summary>

Escalonamos la matriz ampliada:

$`\begin{bmatrix}-2 & 3 & 5 & 2 \\ 4 & -2 & -8 & 2 \\ 2 & -1 & k & -1\end{bmatrix}`$

F₃ → 2F₃ − F₂; F₂ → F₂ + 2F₁:

$`\begin{bmatrix}-2 & 3 & 5 & 2 \\ 0 & 4 & 2 & 6 \\ 0 & 0 & 2 k + 8 & -4\end{bmatrix}`$

La última fila dice $`(2k+8)z=-4.`$ Todo depende de si $`2k+8`$ es cero, y eso pasa cuando $`k=-4.`$

**1)** Si $`k\neq -4,`$ hay tres pivotes: **SCD**.

**2)** **Ningún valor de k** da infinitas soluciones, porque la última fila nunca queda $`0=0.`$

**3)** Si $`k=-4,`$ la última fila dice $`0=-4`$: **incompatible**.

</details>

---

### Ejercicio 1.15

Para el sistema $`x+2y-3z=4;`$ $`3x-y+5z=2;`$ $`4x+y+(a^2-14)z=a+2,`$ hallá los valores de $`a`$ para los que:

**1)** no tiene solución; **2)** tiene solución única; **3)** tiene infinitas soluciones.

<details>
<summary><b>Ver solución</b></summary>

A la tercera ecuación le restamos las otras dos. Se cancelan $`x`$ e $`y`$ y queda:

$`(a^2-16)z=a-4,`$ o sea $`(a-4)(a+4)z=a-4`$

**1)** Si $`a=-4,`$ dice $`0=-8`$: **no tiene solución**.

**2)** Si $`a\neq 4`$ y $`a\neq -4,`$ podemos despejar $`z,`$ y con las otras dos ecuaciones salen $`x`$ e $`y`$: **solución única**.

**3)** Si $`a=4,`$ dice $`0=0.`$ Quedan dos ecuaciones independientes para tres incógnitas: **infinitas soluciones**.

</details>

---

### Ejercicio 1.16

**1)** Demostrá que, si $`ad-bc\neq 0,`$ la forma escalonada reducida de $`\begin{bmatrix}a & b \\ c & d\end{bmatrix}`$ es la identidad.

**2)** Usalo para probar que entonces el sistema $`ax+by=k;`$ $`cx+dy=l`$ tiene solución única.

<details>
<summary><b>Ver solución</b></summary>

**1)** Separamos en dos casos.

*Si* $`a\neq 0`$: con F₂ → F₂ − (c/a)F₁ la segunda fila queda $`\left(0,\ \frac{ad-bc}{a}\right).`$ Ese segundo número no es cero porque $`ad-bc\neq 0.`$ Hay dos pivotes: los dividimos para que valgan 1 y anulamos lo que está arriba del segundo. Queda la identidad.

*Si* $`a=0`$: la condición dice $`-bc\neq 0,`$ entonces $`b\neq 0`$ y $`c\neq 0.`$ Intercambiamos las filas: $`\begin{bmatrix}c & d \\ 0 & b\end{bmatrix}.`$ Otra vez hay dos pivotes no nulos y se llega a la identidad.

**2)** Aplicamos esas mismas operaciones a la matriz ampliada. A la izquierda queda la identidad y a la derecha dos números $`p`$ y $`q.`$ El sistema equivale a $`x=p;`$ $`y=q,`$ que tiene **exactamente una solución**.

</details>

---

### Ejercicio 1.17

¿Para qué valores de $`\lambda`$ el sistema $`(\lambda-3)x+y=0;`$ $`x+(\lambda-3)y=0`$ tiene soluciones no triviales?

<details>
<summary><b>Ver solución</b></summary>

Por el ejercicio anterior, si $`ad-bc\neq 0`$ la única solución es la nula. Buscamos entonces cuándo se anula:

$`(\lambda-3)^2-1=0,`$ o sea $`\lambda-3=1`$ o $`\lambda-3=-1`$

**λ = 4 o λ = 2.** En los dos casos una ecuación es múltiplo de la otra, así que hay soluciones no triviales: con λ = 4 queda $`y=-x,`$ y con λ = 2 queda $`y=x.`$

</details>
