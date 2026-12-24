# Unidad 3 · Determinantes

[← Volver al índice](../README.md) · [Descargar en PDF](unidad-3.pdf)

Ejercicios 3.1 a 3.10 de la guía 2026. Intentá resolver cada uno antes de abrir la solución.

> Material de un estudiante, no oficial, elaborado con asistencia de IA. Las consignas están reformuladas. Puede tener errores.

---

## Lo que hay que saber

El determinante es un número que se calcula para matrices cuadradas. En $`2\times 2`$ es $`ad-bc.`$ En tamaños mayores se puede **desarrollar por una fila**: cada elemento se multiplica por su menor (el determinante que queda al tapar su fila y su columna), con signos alternados.

Para matrices de $`n\times n`$:

- $`\det(AB)=\det A\cdot\det B`$ y $`\det(A^T)=\det A.`$
- $`\det(cA)=c^n\det A`$: el número sale una vez **por cada fila**.
- $`\det(A^{-1})=\frac{1}{\det A}.`$
- $`A`$ tiene inversa si y solo si $`\det A\neq 0.`$
- Intercambiar dos filas cambia el signo; multiplicar una fila por $`c`$ multiplica el determinante por $`c;`$ sumarle a una fila un múltiplo de otra **no lo cambia**.

**Error típico:** $`\det(A+B)`$ no es $`\det A+\det B.`$

## Problemas básicos

### Ejercicio 3.1

Calculá el determinante de cada matriz.

**a)** $`\begin{bmatrix}3 & -1 \\ 2 & 5\end{bmatrix}`$

**b)** $`\begin{bmatrix}0 & 4 \\ -3 & 2\end{bmatrix}`$

**c)** $`\begin{bmatrix}2 & 1 & 2 \\ 0 & 3 & -1 \\ 4 & 1 & 1\end{bmatrix}`$

**d)** $`\begin{bmatrix}2 & 4 & 3 \\ -1 & 3 & 1 \\ 4 & 1 & 2\end{bmatrix}`$

**e)** $`\begin{bmatrix}1 & 1 & -2 & 4 \\ 0 & 1 & 1 & 3 \\ 2 & 2 & -4 & 8 \\ 3 & 4 & 2 & -1\end{bmatrix}`$

**f)** $`\begin{bmatrix}-1 & 1 & 2 & 1 \\ 0 & 3 & 2 & -1 \\ 1 & 4 & 2 & 1 \\ 3 & 1 & 3 & 2\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**a)** $`3 \cdot 5 - (-1) \cdot 2 = 17.`$

**b)** $`0 \cdot 2 - 4 \cdot (-3) = 12.`$

**c)** Desarrollamos por la primera fila, con signos alternados +, −, +. Los menores son:

$`M_{11} = \begin{vmatrix}3 & -1 \\ 1 & 1\end{vmatrix} = 4`$

$`M_{12} = \begin{vmatrix}0 & -1 \\ 4 & 1\end{vmatrix} = 4`$

$`M_{13} = \begin{vmatrix}0 & 3 \\ 4 & 1\end{vmatrix} = -12`$

Entonces el determinante es $`2 \cdot 4 - 4 + 2 \cdot (-12) = -20.`$

**d)** Desarrollamos por la primera fila, con signos alternados +, −, +. Los menores son:

$`M_{11} = \begin{vmatrix}3 & 1 \\ 1 & 2\end{vmatrix} = 5`$

$`M_{12} = \begin{vmatrix}-1 & 1 \\ 4 & 2\end{vmatrix} = -6`$

$`M_{13} = \begin{vmatrix}-1 & 3 \\ 4 & 1\end{vmatrix} = -13`$

Entonces el determinante es $`2 \cdot 5 - 4 \cdot (-6) + 3 \cdot (-13) = -5.`$

**e)** La tercera fila es el doble de la primera, así que con F₃ → F₃ − 2F₁ aparece una fila de ceros. Entonces **el determinante es 0**, sin hacer más cuentas.

**f)** Desarrollamos por la primera fila, con signos alternados +, −, +, −. Los menores son:

$`M_{11}`$ $`= \begin{vmatrix}3 & 2 & -1 \\ 4 & 2 & 1 \\ 1 & 3 & 2\end{vmatrix}`$ $`= -21`$

$`M_{12}`$ $`= \begin{vmatrix}0 & 2 & -1 \\ 1 & 2 & 1 \\ 3 & 3 & 2\end{vmatrix}`$ $`= 5`$

$`M_{13}`$ $`= \begin{vmatrix}0 & 3 & -1 \\ 1 & 4 & 1 \\ 3 & 1 & 2\end{vmatrix}`$ $`= 14`$

$`M_{14}`$ $`= \begin{vmatrix}0 & 3 & 2 \\ 1 & 4 & 2 \\ 3 & 1 & 3\end{vmatrix}`$ $`= -13`$

Entonces el determinante es $`-(-21) - 5 + 2 \cdot 14 - (-13) = 57.`$

</details>

---

### Ejercicio 3.2

$`A`$ y $`B`$ son matrices de $`3\times 3`$ con $`\det A=2`$ y $`\det B=4.`$ Calculá usando propiedades:

**a)** $`\det(3B^{-1})`$

**b)** $`\det(-2A^TB)`$

**c)** $`\det\left((3B^T)^{-1}\right)`$

**d)** $`\det\left(B^{-1}(A^T)^{-1}\right)`$

<details>
<summary><b>Ver solución</b></summary>

**a)** $`3^3\cdot\frac{1}{\det B}=\frac{27}{4}`$

**b)** $`(-2)^3\cdot\det A\cdot\det B=-8\cdot 2\cdot 4=-64`$

**c)** $`\frac{1}{\det(3B^T)}=\frac{1}{3^3\cdot 4}=\frac{1}{108}`$

**d)** $`\frac{1}{\det B}\cdot\frac{1}{\det A}=\frac{1}{4\cdot 2}=\frac{1}{8}`$

</details>

---

### Ejercicio 3.3

Hallá $`\alpha`$ para que $`\det(AB)=-96,`$ con $`A = \begin{bmatrix}1 & -1 & 2 \\ 3 & 1 & 4 \\ 0 & -2 & 5\end{bmatrix}`$ y $`B = \begin{bmatrix}2 & -2 & 3 \\ \alpha & -1 & 4 \\ 2 & \alpha & -2\end{bmatrix}.`$

<details>
<summary><b>Ver solución</b></summary>

No hace falta multiplicar las matrices, porque $`\det(AB)=\det A\cdot\det B.`$

Calculamos $`\det A=16`$ y $`\det B=3\alpha^2-12\alpha-6.`$ Entonces:

$`16(3\alpha^2-12\alpha-6)=-96`$

Dividimos por 16: $`3\alpha^2-12\alpha-6=-6,`$ o sea $`3\alpha(\alpha-4)=0.`$ **α = 0 o α = 4.**

</details>

---

### Ejercicio 3.4

Hallá $`\alpha`$ para que $`\det(A+B)=0,`$ con $`A = \begin{bmatrix}- \alpha & 2 \\ 2 \alpha & 5\end{bmatrix}`$ y $`B = \begin{bmatrix}-1 & \alpha \\ 0 & -2\end{bmatrix}.`$

<details>
<summary><b>Ver solución</b></summary>

El determinante de una suma no se puede separar, así que primero sumamos: $`A+B = \begin{bmatrix}-\alpha-1 & \alpha+2 \\ 2\alpha & 3\end{bmatrix}.`$

$`3(-\alpha-1)-2\alpha(\alpha+2)`$ $`=-2\alpha^2-7\alpha-3`$ $`=0`$

La ecuación $`2\alpha^2+7\alpha+3=0`$ tiene soluciones $`\alpha=\frac{-7\pm\sqrt{25}}{4}.`$ **α = −3 o α = −1/2.**

</details>

---

### Ejercicio 3.5

Calculá $`\det C`$ sabiendo que $`A = \begin{bmatrix}1 & 2 & 3 \\ 0 & -1 & 0 \\ 2 & 3 & 4\end{bmatrix},`$ que $`B`$ y $`C`$ son de $`3\times 3,`$ que $`\det B=4`$ y que $`\det(A^{-1}\,2BC^T)=-48.`$

<details>
<summary><b>Ver solución</b></summary>

Desarrollando por la segunda fila, $`\det A=-1\cdot(1\cdot 4-3\cdot 2)=2.`$

Por propiedades: $`\det(A^{-1}\,2BC^T)=\frac{1}{2}\cdot 2^3\cdot 4\cdot\det C`$ $`=16\det C.`$

Igualamos: $`16\det C=-48.`$ **det C = −3.**

</details>

---

## Problemas avanzados

### Ejercicio 3.6

Si $`\begin{vmatrix}a & b & c \\ d & e & f \\ g & h & i\end{vmatrix} = -10,`$ calculá usando propiedades:

**a)** $`\begin{vmatrix}2a & d & g \\ 2b & e & h \\ 2c & f & i\end{vmatrix}`$

**b)** $`\begin{vmatrix}g & h & i \\ a & b & c \\ 2a+d & 2b+e & 2c+f\end{vmatrix}`$

**c)** $`\begin{vmatrix}d & e & f \\ a & b & c \\ -2g+a & -2h+b & -2i+c\end{vmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**a)** Es la traspuesta (no cambia el determinante) con la primera columna multiplicada por 2: $`2\cdot(-10)`$ = **−20**.

**b)** A la tercera fila le sacamos el doble de la segunda, que no cambia el valor, y quedan las filas 3, 1, 2 de la original. Para ordenarlas hacen falta dos intercambios, así que el signo no cambia: **−10**.

**c)** A la tercera fila le restamos la segunda, que no cambia el valor, y queda $`-2`$ por la fila 3. Las otras dos están intercambiadas, lo que cambia el signo: $`(-1)\cdot(-2)\cdot(-10)`$ = **−20**.

</details>

---

### Ejercicio 3.7

Decidí si cada afirmación es verdadera o falsa. Las matrices son de $`n\times n`$ y $`|A|`$ es el determinante de $`A.`$

**a)** $`|A+B|=|A|+|B|`$

**b)** Si $`A`$ es inversible, entonces $`|A|=0.`$

**c)** Si $`A`$ y $`B`$ son inversibles, entonces $`AB`$ también.

**d)** $`|AA^T|=|A|^2`$

**e)** $`|A|=\frac{1}{|A^{-1}|},`$ si $`A`$ es inversible.

**f)** Si $`|A|=|B|,`$ entonces $`A=B.`$

**g)** Si $`A`$ y $`B`$ son inversibles, entonces $`A+B`$ también.

**h)** Si $`A`$ es inversible, entonces $`\alpha A`$ también, para todo $`\alpha`$ real.

**i)** Si $`|A||B|=1,`$ entonces $`B`$ es la inversa de $`A.`$

**j)** Si $`|A||B|=1,`$ entonces $`A`$ y $`B`$ son inversibles.

<details>
<summary><b>Ver solución</b></summary>

Para mostrar que una afirmación es falsa alcanza un contraejemplo; acá son de $`2\times 2.`$

**a)** **Falsa.** Con $`A=B=I`$: $`|2I|=4,`$ pero $`|I|+|I|=2.`$

**b)** **Falsa.** Es al revés: es inversible cuando $`|A|\neq 0.`$

**c)** **Verdadera.** $`|AB|=|A||B|`$ es producto de dos números no nulos. Además, $`(AB)^{-1}=B^{-1}A^{-1}.`$

**d)** **Verdadera.** $`|AA^T|=|A||A^T|=|A||A|.`$

**e)** **Verdadera.** Sale de $`|A||A^{-1}|=|I|=1.`$

**f)** **Falsa.** La identidad y $`\begin{bmatrix}2 & 0 \\ 0 & \frac{1}{2}\end{bmatrix}`$ tienen determinante 1 y son distintas.

**g)** **Falsa.** $`I`$ y $`-I`$ son inversibles, pero su suma es la matriz nula.

**h)** **Falsa.** Con $`\alpha=0`$ queda la matriz nula.

**i)** **Falsa.** Con $`A=I`$ y $`B=`$ $`\begin{bmatrix}2 & 0 \\ 0 & \frac{1}{2}\end{bmatrix}`$ el producto de determinantes es 1, pero $`AB`$ no es la identidad.

**j)** **Verdadera.** Si el producto es 1, ninguno de los dos determinantes puede ser cero.

</details>

---

### Ejercicio 3.8

¿Para qué valores de $`\alpha`$ **no** es inversible la matriz $`\begin{bmatrix}-\alpha & \alpha-1 & \alpha+1 \\ 1 & 2 & 3 \\ 2-\alpha & \alpha+3 & \alpha+7\end{bmatrix}`$?

<details>
<summary><b>Ver solución</b></summary>

Miramos las filas: si a la primera le sumamos el doble de la segunda, da $`(2-\alpha,\ \alpha+3,\ \alpha+7),`$ que es la tercera.

Como una fila es combinación de las otras, el determinante es 0 siempre. **No es inversible para ningún valor de α**, es decir, la respuesta es: todos los reales.

</details>

---

### Ejercicio 3.9

Para el sistema $`x+y+z=1;`$ $`2x+ky+z=2;`$ $`3x+y+kz=k+2,`$ hallá los valores de $`k`$ que lo hacen:

**a)** compatible determinado;

**b)** compatible indeterminado;

**c)** incompatible.

<details>
<summary><b>Ver solución</b></summary>

Calculamos el determinante de la matriz de coeficientes: $`k^2-5k+4=(k-1)(k-4).`$

**Si** $`k\neq 1`$ **y** $`k\neq 4,`$ el determinante no es cero y hay solución única. Los otros dos valores se estudian aparte.

**Si** $`k=1.`$ Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 1 & 1 & 1 \\ 2 & 1 & 1 & 2 \\ 3 & 1 & 1 & 3\end{bmatrix}`$

F₂ → F₂ − 2F₁; F₃ → F₃ − 3F₁:

$`\begin{bmatrix}1 & 1 & 1 & 1 \\ 0 & -1 & -1 & 0 \\ 0 & -2 & -2 & 0\end{bmatrix}`$

F₂ → −F₂; F₃ → F₃ + 2F₂:

$`\begin{bmatrix}1 & 1 & 1 & 1 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁ − F₂:

$`\begin{bmatrix}1 & 0 & 0 & 1 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

**Sistema compatible indeterminado (SCI): tiene infinitas soluciones.**

$`x = 1;`$ $`y = - z,`$ con $`z`$ libre.

**Si** $`k=4.`$ Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 1 & 1 & 1 \\ 2 & 4 & 1 & 2 \\ 3 & 1 & 4 & 6\end{bmatrix}`$

F₂ → F₂ − 2F₁; F₃ → F₃ − 3F₁:

$`\begin{bmatrix}1 & 1 & 1 & 1 \\ 0 & 2 & -1 & 0 \\ 0 & -2 & 1 & 3\end{bmatrix}`$

F₃ → F₃ + F₂:

$`\begin{bmatrix}1 & 1 & 1 & 1 \\ 0 & 2 & -1 & 0 \\ 0 & 0 & 0 & 3\end{bmatrix}`$

La fila 3 dice $`0 = 3,`$ que es imposible. **Sistema incompatible: no tiene solución.**

**Respuesta:** a) k ≠ 1 y k ≠ 4; b) k = 1; c) k = 4.

</details>

---

### Ejercicio 3.10

(Opcional) Lo mismo para el sistema $`x+y+z=1;`$ $`x+ky+z=1;`$ $`x+y+k^2z=k`$:

**a)** compatible determinado;

**b)** compatible indeterminado;

**c)** incompatible.

<details>
<summary><b>Ver solución</b></summary>

Le restamos la primera ecuación a las otras dos:

$`(k-1)y=0;`$ $`(k^2-1)z=k-1`$

**Si** $`k\neq 1`$ **y** $`k\neq -1,`$ las dos se pueden despejar y hay solución única.

**Si** $`k=1,`$ las dos dicen $`0=0.`$ Queda solo $`x+y+z=1`$: infinitas soluciones, con $`y`$ y $`z`$ libres.

**Si** $`k=-1,`$ la segunda dice $`0=-2`$: no hay solución.

**Respuesta:** a) k ≠ 1 y k ≠ −1; b) k = 1; c) k = −1.

</details>
