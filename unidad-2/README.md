# Unidad 2 · Matrices

[← Volver al índice](../README.md) · [Descargar en PDF](unidad-2.pdf)

Ejercicios 2.1 a 2.12 de la guía 2026. Intentá resolver cada uno antes de abrir la solución.

> Material de un estudiante, no oficial, elaborado con asistencia de IA. Las consignas están reformuladas. Puede tener errores.

---

## Lo que hay que saber

- **Suma:** solo se pueden sumar matrices del mismo tamaño.
- **Producto:** $`AB`$ existe cuando la cantidad de columnas de $`A`$ es igual a la de filas de $`B.`$ Si $`A`$ es de $`m\times n`$ y $`B`$ de $`n\times p,`$ el resultado es de $`m\times p.`$
- **El orden importa:** en general $`AB\neq BA.`$
- **Traspuesta:** $`A^T`$ cambia filas por columnas, y $`(AB)^T=B^TA^T.`$
- **Inversa:** $`A^{-1}`$ cumple $`AA^{-1}=I.`$ Se calcula reduciendo $`[A|I]`$ hasta llegar a $`[I|A^{-1}].`$ Si no aparece la identidad, no hay inversa.

Una matriz cuadrada se llama **idempotente** si $`A^2=A,`$ **involutiva** si $`A^2=I,`$ **simétrica** si $`A^T=A`$ y **antisimétrica** si $`A^T=-A.`$

## Problemas básicos

### Ejercicio 2.1

$`A`$ y $`B`$ son de $`4\times 5,`$ $`C`$ de $`5\times 2,`$ $`D`$ de $`4\times 2`$ y $`E`$ de $`5\times 4.`$ Decidí si cada expresión está definida y, si lo está, de qué tamaño es el resultado.

**1)** $`BA`$

**2)** $`AC+D`$

**3)** $`AE+B`$

**4)** $`AB+B`$

**5)** $`E(A+B)`$

**6)** $`E(AC)`$

<details>
<summary><b>Ver solución</b></summary>

**1)** **No:** $`B`$ tiene 5 columnas y $`A`$ tiene 4 filas.

**2)** **Sí:** $`AC`$ es de $`4\times 2,`$ igual que $`D.`$ Resultado: $`4\times 2.`$

**3)** **No:** $`AE`$ es de $`4\times 4`$ y $`B`$ de $`4\times 5,`$ no se pueden sumar.

**4)** **No:** $`AB`$ no existe, porque $`A`$ tiene 5 columnas y $`B`$ tiene 4 filas.

**5)** **Sí:** $`A+B`$ es de $`4\times 5.`$ Resultado: $`5\times 5.`$

**6)** **Sí:** $`AC`$ es de $`4\times 2.`$ Resultado: $`5\times 2.`$

</details>

---

### Ejercicio 2.2

Dadas las matrices

$`A = \begin{bmatrix}3 & 0 \\ -1 & 2 \\ 1 & 1\end{bmatrix}`$

$`B = \begin{bmatrix}4 & -1 \\ 0 & 2\end{bmatrix}`$

$`C = \begin{bmatrix}1 & 4 & 2 \\ 3 & 1 & 5\end{bmatrix}`$

$`D = \begin{bmatrix}1 & 5 & 2 \\ -1 & 0 & 1 \\ 3 & 2 & 4\end{bmatrix}`$

$`E = \begin{bmatrix}6 & 1 & 3 \\ -1 & 1 & 2 \\ 4 & 1 & 3\end{bmatrix}`$

calculá:

**1)** $`AB`$

**2)** $`D+E`$

**3)** $`D-E`$

**4)** $`DE`$

**5)** $`ED`$

**6)** $`-7B`$

<details>
<summary><b>Ver solución</b></summary>

Cada entrada de un producto es una fila de la primera matriz por una columna de la segunda. Por ejemplo, la entrada de la fila 1 y columna 1 de $`AB`$ es $`3\cdot 4+0\cdot 0=12.`$

**1)** $`AB = \begin{bmatrix}12 & -3 \\ -4 & 5 \\ 4 & 1\end{bmatrix}`$

**2)** $`D+E = \begin{bmatrix}7 & 6 & 5 \\ -2 & 1 & 3 \\ 7 & 3 & 7\end{bmatrix}`$

**3)** $`D-E`$ $`= \begin{bmatrix}-5 & 4 & -1 \\ 0 & -1 & -1 \\ -1 & 1 & 1\end{bmatrix}`$

**4)** $`DE = \begin{bmatrix}9 & 8 & 19 \\ -2 & 0 & 0 \\ 32 & 9 & 25\end{bmatrix}`$

**5)** $`ED`$ $`= \begin{bmatrix}14 & 36 & 25 \\ 4 & -1 & 7 \\ 12 & 26 & 21\end{bmatrix}`$

**6)** $`-7B = \begin{bmatrix}-28 & 7 \\ 0 & -14\end{bmatrix}`$

Notá que $`DE\neq ED.`$

</details>

---

### Ejercicio 2.3

Con las matrices del ejercicio 2.2, calculá lo que se pueda:

**a)** $`3C-D`$

**b)** $`(3E)D`$

**c)** $`(AB)C`$

**d)** $`A(BC)`$

**e)** $`(4B)C+2B`$

**f)** $`D+E^2`$

<details>
<summary><b>Ver solución</b></summary>

**a)** **No se puede:** $`3C`$ es de $`2\times 3`$ y $`D`$ de $`3\times 3.`$

**b)** Es el triple de $`ED`$: $`\begin{bmatrix}42 & 108 & 75 \\ 12 & -3 & 21 \\ 36 & 78 & 63\end{bmatrix}`$

**c)** $`\begin{bmatrix}3 & 45 & 9 \\ 11 & -11 & 17 \\ 7 & 17 & 13\end{bmatrix}`$

**d)** $`\begin{bmatrix}3 & 45 & 9 \\ 11 & -11 & 17 \\ 7 & 17 & 13\end{bmatrix}.`$ Da lo mismo que el inciso anterior, porque el producto es asociativo.

**e)** **No se puede:** $`(4B)C`$ es de $`2\times 3`$ y $`2B`$ de $`2\times 2.`$

**f)** Primero $`E^2`$ $`= \begin{bmatrix}47 & 10 & 29 \\ 1 & 2 & 5 \\ 35 & 8 & 23\end{bmatrix}.`$ Entonces $`D+E^2`$ $`= \begin{bmatrix}48 & 15 & 31 \\ 0 & 2 & 6 \\ 38 & 10 & 27\end{bmatrix}`$

</details>

---

### Ejercicio 2.4

Dadas $`A = \begin{bmatrix}3 & -2 & 7 \\ 6 & 5 & 4 \\ 0 & 4 & 9\end{bmatrix}`$ y $`B = \begin{bmatrix}6 & -2 & 4 \\ 0 & 1 & 3 \\ 7 & 7 & 5\end{bmatrix},`$ calculá **sin hacer los productos completos**:

**a)** la primera fila de $`AB`$

**b)** la tercera fila de $`AB`$

**c)** la segunda columna de $`AB`$

**d)** la primera columna de $`BA`$

**e)** la tercera fila de $`AA`$

**f)** la tercera columna de $`AA`$

<details>
<summary><b>Ver solución</b></summary>

Una fila del producto usa solo esa fila de la primera matriz. Una columna del producto usa solo esa columna de la segunda.

**a)** $`\begin{bmatrix}3 & -2 & 7\end{bmatrix} B = \begin{bmatrix}67 & 41 & 41\end{bmatrix}`$

**b)** $`\begin{bmatrix}0 & 4 & 9\end{bmatrix} B = \begin{bmatrix}63 & 67 & 57\end{bmatrix}`$

**c)** $`A \begin{bmatrix}-2 \\ 1 \\ 7\end{bmatrix} = \begin{bmatrix}41 \\ 21 \\ 67\end{bmatrix}`$

**d)** $`B \begin{bmatrix}3 \\ 6 \\ 0\end{bmatrix} = \begin{bmatrix}6 \\ 6 \\ 63\end{bmatrix}`$

**e)** $`\begin{bmatrix}0 & 4 & 9\end{bmatrix} A = \begin{bmatrix}24 & 56 & 97\end{bmatrix}`$

**f)** $`A \begin{bmatrix}7 \\ 4 \\ 9\end{bmatrix} = \begin{bmatrix}76 \\ 98 \\ 97\end{bmatrix}`$

</details>

---

### Ejercicio 2.5

Hallá, si existe, la inversa de cada matriz.

$`A = \begin{bmatrix}1 & 2 \\ 2 & 5\end{bmatrix}`$

$`B = \begin{bmatrix}1 & 2 \\ 2 & a\end{bmatrix}`$

$`C = \begin{bmatrix}1 & 2 & 3 \\ 2 & 5 & 7 \\ -2 & -4 & -5\end{bmatrix}`$

$`D`$ $`= \begin{bmatrix}1 & 3 & -5 & 7 \\ 0 & 1 & 2 & -3 \\ 0 & 0 & 1 & 2 \\ 0 & 0 & 0 & 1\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**Matriz A.** Ponemos la identidad a la derecha y reducimos por filas hasta que aparezca a la izquierda:

$`\begin{bmatrix}1 & 2 & 1 & 0 \\ 2 & 5 & 0 & 1\end{bmatrix}`$

F₂ → F₂ − 2F₁:

$`\begin{bmatrix}1 & 2 & 1 & 0 \\ 0 & 1 & -2 & 1\end{bmatrix}`$

F₁ → F₁ − 2F₂:

$`\begin{bmatrix}1 & 0 & 5 & -2 \\ 0 & 1 & -2 & 1\end{bmatrix}`$

**Inversa:** $`\begin{bmatrix}5 & -2 \\ -2 & 1\end{bmatrix}`$

**Matriz B.** Con F₂ → F₂ − 2F₁ la segunda fila queda $`(0,\ a-4).`$

- Si $`a=4,`$ aparece una fila de ceros: **no tiene inversa**.
- Si $`a\neq 4,`$ seguimos reduciendo y resulta $`B^{-1} = \frac{1}{a-4}\begin{bmatrix}a & -2 \\ -2 & 1\end{bmatrix}.`$

**Matriz C.** Ponemos la identidad a la derecha y reducimos por filas hasta que aparezca a la izquierda:

$`\begin{bmatrix}1 & 2 & 3 & 1 & 0 & 0 \\ 2 & 5 & 7 & 0 & 1 & 0 \\ -2 & -4 & -5 & 0 & 0 & 1\end{bmatrix}`$

F₂ → F₂ − 2F₁; F₃ → F₃ + 2F₁:

$`\begin{bmatrix}1 & 2 & 3 & 1 & 0 & 0 \\ 0 & 1 & 1 & -2 & 1 & 0 \\ 0 & 0 & 1 & 2 & 0 & 1\end{bmatrix}`$

F₁ → F₁ − 3F₃; F₂ → F₂ − F₃:

$`\begin{bmatrix}1 & 2 & 0 & -5 & 0 & -3 \\ 0 & 1 & 0 & -4 & 1 & -1 \\ 0 & 0 & 1 & 2 & 0 & 1\end{bmatrix}`$

F₁ → F₁ − 2F₂:

$`\begin{bmatrix}1 & 0 & 0 & 3 & -2 & -1 \\ 0 & 1 & 0 & -4 & 1 & -1 \\ 0 & 0 & 1 & 2 & 0 & 1\end{bmatrix}`$

**Inversa:** $`\begin{bmatrix}3 & -2 & -1 \\ -4 & 1 & -1 \\ 2 & 0 & 1\end{bmatrix}`$

**Matriz D.** Ponemos la identidad a la derecha y reducimos por filas hasta que aparezca a la izquierda:

$`\begin{bmatrix}1 & 3 & -5 & 7 & 1 & 0 & 0 & 0 \\ 0 & 1 & 2 & -3 & 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 2 & 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 & 0 & 0 & 0 & 1\end{bmatrix}`$

F₁ → F₁ − 7F₄; F₂ → F₂ + 3F₄; F₃ → F₃ − 2F₄:

$`\begin{bmatrix}1 & 3 & -5 & 0 & 1 & 0 & 0 & -7 \\ 0 & 1 & 2 & 0 & 0 & 1 & 0 & 3 \\ 0 & 0 & 1 & 0 & 0 & 0 & 1 & -2 \\ 0 & 0 & 0 & 1 & 0 & 0 & 0 & 1\end{bmatrix}`$

F₁ → F₁ + 5F₃; F₂ → F₂ − 2F₃:

$`\begin{bmatrix}1 & 3 & 0 & 0 & 1 & 0 & 5 & -17 \\ 0 & 1 & 0 & 0 & 0 & 1 & -2 & 7 \\ 0 & 0 & 1 & 0 & 0 & 0 & 1 & -2 \\ 0 & 0 & 0 & 1 & 0 & 0 & 0 & 1\end{bmatrix}`$

F₁ → F₁ − 3F₂:

$`\begin{bmatrix}1 & 0 & 0 & 0 & 1 & -3 & 11 & -38 \\ 0 & 1 & 0 & 0 & 0 & 1 & -2 & 7 \\ 0 & 0 & 1 & 0 & 0 & 0 & 1 & -2 \\ 0 & 0 & 0 & 1 & 0 & 0 & 0 & 1\end{bmatrix}`$

**Inversa:** $`\begin{bmatrix}1 & -3 & 11 & -38 \\ 0 & 1 & -2 & 7 \\ 0 & 0 & 1 & -2 \\ 0 & 0 & 0 & 1\end{bmatrix}`$

</details>

---

## Problemas avanzados

### Ejercicio 2.6

Hallá $`a,`$ $`b,`$ $`c`$ y $`d`$ si $`\begin{bmatrix}a-b & b+c \\ 3d+c & 2a-4d\end{bmatrix}`$ $`= \begin{bmatrix}8 & 1 \\ 7 & 6\end{bmatrix}.`$

<details>
<summary><b>Ver solución</b></summary>

Dos matrices son iguales cuando coinciden entrada por entrada. Queda el sistema $`a-b=8;`$ $`b+c=1;`$ $`c+3d=7;`$ $`2a-4d=6.`$ Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & -1 & 0 & 0 & 8 \\ 0 & 1 & 1 & 0 & 1 \\ 0 & 0 & 1 & 3 & 7 \\ 2 & 0 & 0 & -4 & 6\end{bmatrix}`$

F₄ → F₄ − 2F₁:

$`\begin{bmatrix}1 & -1 & 0 & 0 & 8 \\ 0 & 1 & 1 & 0 & 1 \\ 0 & 0 & 1 & 3 & 7 \\ 0 & 2 & 0 & -4 & -10\end{bmatrix}`$

F₄ → F₄ − 2F₂:

$`\begin{bmatrix}1 & -1 & 0 & 0 & 8 \\ 0 & 1 & 1 & 0 & 1 \\ 0 & 0 & 1 & 3 & 7 \\ 0 & 0 & -2 & -4 & -12\end{bmatrix}`$

F₄ → F₄ + 2F₃:

$`\begin{bmatrix}1 & -1 & 0 & 0 & 8 \\ 0 & 1 & 1 & 0 & 1 \\ 0 & 0 & 1 & 3 & 7 \\ 0 & 0 & 0 & 2 & 2\end{bmatrix}`$

F₄ → F₄/2:

$`\begin{bmatrix}1 & -1 & 0 & 0 & 8 \\ 0 & 1 & 1 & 0 & 1 \\ 0 & 0 & 1 & 3 & 7 \\ 0 & 0 & 0 & 1 & 1\end{bmatrix}`$

F₃ → F₃ − 3F₄:

$`\begin{bmatrix}1 & -1 & 0 & 0 & 8 \\ 0 & 1 & 1 & 0 & 1 \\ 0 & 0 & 1 & 0 & 4 \\ 0 & 0 & 0 & 1 & 1\end{bmatrix}`$

F₂ → F₂ − F₃:

$`\begin{bmatrix}1 & -1 & 0 & 0 & 8 \\ 0 & 1 & 0 & 0 & -3 \\ 0 & 0 & 1 & 0 & 4 \\ 0 & 0 & 0 & 1 & 1\end{bmatrix}`$

F₁ → F₁ + F₂:

$`\begin{bmatrix}1 & 0 & 0 & 0 & 5 \\ 0 & 1 & 0 & 0 & -3 \\ 0 & 0 & 1 & 0 & 4 \\ 0 & 0 & 0 & 1 & 1\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`a = 5,\quad b = -3,\quad c = 4,\quad d = 1`$

**Verificación.** $`5 - \left(-3\right) = 8;`$ $`\left(-3\right) + 4 = 1;`$ $`4 + 3 \cdot 1 = 7;`$ $`2 \cdot 5 - 4 \cdot 1 = 6.`$

</details>

---

### Ejercicio 2.7

Hallá, si existen, $`a,`$ $`b,`$ $`c`$ y $`d`$ que cumplan

$`3\begin{bmatrix}a & b \\ c & d\end{bmatrix}`$ $`= \begin{bmatrix}a & 6 \\ -1 & -d\end{bmatrix}`$ $`{}+ \begin{bmatrix}4 & a+b \\ c+d-1 & 2d+3\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

Igualamos entrada por entrada:

- $`3a=a+4,`$ entonces $`a=2.`$
- $`3d=-d+2d+3,`$ entonces $`2d=3`$ y $`d=\frac{3}{2}.`$
- $`3b=6+a+b,`$ entonces $`2b=8`$ y $`b=4.`$
- $`3c=-1+c+d-1,`$ entonces $`2c=d-2=-\frac{1}{2}`$ y $`c=-\frac{1}{4}.`$

**a = 2, b = 4, c = −1/4, d = 3/2.**

</details>

---

### Ejercicio 2.8

Hallá la matriz $`X`$ de $`2\times 3`$ que cumple $`2X-5A=5X+B^T,`$ con $`A = \begin{bmatrix}2 & -1 & 4 \\ 3 & 1 & 2\end{bmatrix}`$ y $`B = \begin{bmatrix}2 & 0 \\ 1 & 4 \\ -1 & 6\end{bmatrix}.`$

<details>
<summary><b>Ver solución</b></summary>

Juntamos las $`X`$: $`-3X=5A+B^T,`$ entonces $`X=-\frac{1}{3}(5A+B^T).`$

$`5A+B^T`$ $`= \begin{bmatrix}10 & -5 & 20 \\ 15 & 5 & 10\end{bmatrix}`$ $`{}+ \begin{bmatrix}2 & 1 & -1 \\ 0 & 4 & 6\end{bmatrix}`$ $`= \begin{bmatrix}12 & -4 & 19 \\ 15 & 9 & 16\end{bmatrix}`$

$`X = \begin{bmatrix}-4 & \frac{4}{3} & - \frac{19}{3} \\ -5 & -3 & - \frac{16}{3}\end{bmatrix}`$

</details>

---

### Ejercicio 2.9

Hallá $`a`$ y $`b`$ para que $`A = \begin{bmatrix}2 & -1 \\ a & b\end{bmatrix}`$ sea idempotente.

<details>
<summary><b>Ver solución</b></summary>

Tiene que cumplirse $`A^2=A.`$ Calculamos $`A^2 = \begin{bmatrix}4 - a & - b - 2 \\ a b + 2 a & - a + b^{2}\end{bmatrix}`$ e igualamos la primera fila con la de $`A`$:

- $`4-a=2,`$ entonces $`a=2.`$
- $`-2-b=-1,`$ entonces $`b=-1.`$

Con esos valores la segunda fila también coincide: $`2a+ab=4-2=2`$ y $`b^2-a=1-2=-1.`$ **a = 2 y b = −1.**

</details>

---

### Ejercicio 2.10

Decidí si cada afirmación es verdadera o falsa y justificá.

**a)** $`A = \begin{bmatrix}-1 & 3 & 5 \\ 1 & -3 & -5 \\ -1 & 3 & 5\end{bmatrix}`$ es idempotente.

**b)** $`B = \begin{bmatrix}-1 & -1 & -1 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}`$ es involutiva.

**c)** Si $`A`$ y $`B`$ no son nulas y se pueden multiplicar, entonces $`AB`$ no es nula.

**d)** $`A = \begin{bmatrix}-1 & 0 \\ 0 & 4\end{bmatrix}`$ y $`B = \begin{bmatrix}0 & 5 \\ 7 & 0\end{bmatrix}`$ conmutan.

<details>
<summary><b>Ver solución</b></summary>

**a)** **Verdadera.** Al multiplicar $`A`$ por sí misma se obtiene otra vez $`A.`$

**b)** **Verdadera.** Al multiplicar $`B`$ por sí misma se obtiene la identidad.

**c)** **Falsa.** Por ejemplo, $`\begin{bmatrix}1 & 0 \\ 0 & 0\end{bmatrix}\begin{bmatrix}0 & 0 \\ 0 & 1\end{bmatrix}`$ $`= \begin{bmatrix}0 & 0 \\ 0 & 0\end{bmatrix}`$ y ninguna de las dos es nula.

**d)** **Falsa.** $`AB = \begin{bmatrix}0 & -5 \\ 28 & 0\end{bmatrix},`$ pero $`BA = \begin{bmatrix}0 & 20 \\ -7 & 0\end{bmatrix}.`$

</details>

---

### Ejercicio 2.11

Demostrá, para matrices de los tamaños que correspondan:

**a)** $`A+A^T`$ es simétrica, si $`A`$ es cuadrada.

**b)** Si una matriz es involutiva, es igual a su inversa.

**c)** $`A-A^T`$ es antisimétrica, si $`A`$ es cuadrada.

**d)** $`AA^T`$ es simétrica, aunque $`A`$ sea de $`m\times n.`$

**e)** Si $`A`$ es idempotente, entonces $`(A-I)^2=I-A.`$

**f)** Si $`A`$ y $`B`$ son idempotentes y conmutan, entonces $`AB`$ es idempotente.

**g)** $`A`$ es involutiva si y solo si $`(I-A)(I+A)=0.`$

<details>
<summary><b>Ver solución</b></summary>

**a)** Trasponemos: $`(A+A^T)^T`$ $`=A^T+(A^T)^T`$ $`=A^T+A`$ $`=A+A^T.`$ Da la misma matriz, así que es simétrica.

**b)** Si $`A^2=I,`$ entonces $`A\cdot A=I.`$ Eso dice justamente que la inversa de $`A`$ es $`A.`$

**c)** Trasponemos: $`(A-A^T)^T=A^T-A=-(A-A^T).`$ Da la opuesta, así que es antisimétrica.

**d)** Trasponemos un producto invirtiendo el orden: $`(AA^T)^T=(A^T)^TA^T=AA^T.`$

**e)** Desarrollamos: $`(A-I)^2=A^2-A-A+I.`$ Como $`A^2=A,`$ queda $`A-2A+I=I-A.`$

**f)** $`(AB)^2=ABAB.`$ Como $`BA=AB,`$ eso es $`AABB=A^2B^2=AB.`$

**g)** Desarrollamos: $`(I-A)(I+A)`$ $`=I+A-A-A^2`$ $`=I-A^2.`$ Eso es la matriz nula exactamente cuando $`A^2=I.`$

</details>

---

### Ejercicio 2.12

**a)** Desarrollá $`(A+B)^2`$ de manera que valga para matrices cuadradas cualesquiera del mismo tamaño.

**b)** Probá que, si $`AB=BA,`$ entonces $`(A+B)^2=A^2+2AB+B^2.`$

**c)** ¿Qué condición tienen que cumplir $`A`$ y $`B`$ para que $`(A+B)^2\neq A^2+2AB+B^2`$?

<details>
<summary><b>Ver solución</b></summary>

**a)** $`(A+B)^2`$ $`=(A+B)(A+B)`$ $`=A^2+AB+BA+B^2.`$ Los términos del medio no se pueden juntar, porque el orden importa.

**b)** Si $`BA=AB,`$ los términos del medio son $`AB+AB=2AB,`$ y queda $`A^2+2AB+B^2.`$

**c)** Restamos las dos expresiones: $`(A+B)^2-(A^2+2AB+B^2)=BA-AB.`$ La diferencia no es nula exactamente cuando **las matrices no conmutan**: $`AB\neq BA.`$

</details>
