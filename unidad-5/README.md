# Unidad 5 · Espacios vectoriales

[← Volver al índice](../README.md) · [Descargar en PDF](unidad-5.pdf)

Ejercicios 5.1 a 5.39 de la guía 2026. Intentá resolver cada uno antes de abrir la solución.

> Material de un estudiante, no oficial, elaborado con asistencia de IA. Las consignas están reformuladas. Puede tener errores.

---

## Lo que hay que saber

- **Subespacio:** contiene al vector nulo, y al sumar dos de sus vectores o multiplicar uno por un número el resultado sigue adentro. **Control rápido:** si no contiene al cero, no es subespacio.
- **Combinación lineal** de $`v_1,\dots,v_k`$: un vector de la forma $`c_1v_1+\dots+c_kv_k.`$ El conjunto de todas ellas es el subespacio **generado** por esos vectores.
- **Linealmente independientes (LI):** la única combinación que da el vector nulo es la que tiene todos los coeficientes iguales a cero. Si hay otra, son **linealmente dependientes (LD)**.
- **Base:** conjunto LI que genera el espacio. La **dimensión** es la cantidad de vectores de una base.

**Cómo decidirlo:** ponemos los vectores como columnas y reducimos por filas. Si hay un pivote por columna, son LI. Los vectores **originales** de las columnas con pivote forman una base de lo que generan.

Para las soluciones de $`Ax=0`$: dimensión = cantidad de incógnitas − rango.

## Espacios y subespacios

### Ejercicio 5.1

Dados $`u=(2,0,-1,3),`$ $`v=(5,4,7,-1)`$ y $`w=(6,2,0,9),`$ calculá:

**a)** $`u-v`$

**b)** $`7v+3w`$

**c)** $`-w+v`$

**d)** $`3(u-7v)`$

**e)** $`-3v-8w`$

**f)** $`2v-(u+w)`$

<details>
<summary><b>Ver solución</b></summary>

**a)** $`u-v=(-3,\ -4,\ -8,\ 4)`$

**b)** $`7v+3w=(53,\ 34,\ 49,\ 20)`$

**c)** $`-w+v=(-1,\ 2,\ 7,\ -10)`$

**d)** $`3(u-7v)=(-99,\ -84,\ -150,\ 30)`$

**e)** $`-3v-8w=(-63,\ -28,\ -21,\ -69)`$

**f)** $`2v-(u+w)=(2,\ 6,\ 15,\ -14)`$

</details>

---

### Ejercicio 5.2

Con los vectores del 5.1, hallá $`x`$ si $`2u-v+x=7x+w.`$

<details>
<summary><b>Ver solución</b></summary>

Pasamos las $`x`$ al mismo lado: $`6x=2u-v-w=(-7,\ -6,\ -9,\ -2).`$ Dividimos por 6: **x = (−7/6, −1, −3/2, −1/3)**.

</details>

---

### Ejercicio 5.3

Hallá $`c_1,c_2,c_3,c_4`$ tales que $`c_1(-1,3,2,0)+c_2(2,0,4,-1)`$ $`{}+c_3(7,1,1,4)+c_4(6,3,1,2)`$ $`=(0,5,6,-3).`$

<details>
<summary><b>Ver solución</b></summary>

Cada coordenada da una ecuación. Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}-1 & 2 & 7 & 6 & 0 \\ 3 & 0 & 1 & 3 & 5 \\ 2 & 4 & 1 & 1 & 6 \\ 0 & -1 & 4 & 2 & -3\end{bmatrix}`$

F₁ → −F₁; F₂ → F₂ − 3F₁; F₃ → F₃ − 2F₁:

$`\begin{bmatrix}1 & -2 & -7 & -6 & 0 \\ 0 & 6 & 22 & 21 & 5 \\ 0 & 8 & 15 & 13 & 6 \\ 0 & -1 & 4 & 2 & -3\end{bmatrix}`$

F₂ ↔ F₄; F₂ → −F₂; F₃ → F₃ − 8F₂; F₄ → F₄ − 6F₂:

$`\begin{bmatrix}1 & -2 & -7 & -6 & 0 \\ 0 & 1 & -4 & -2 & 3 \\ 0 & 0 & 47 & 29 & -18 \\ 0 & 0 & 46 & 33 & -13\end{bmatrix}`$

F₄ → 47F₄ − 46F₃:

$`\begin{bmatrix}1 & -2 & -7 & -6 & 0 \\ 0 & 1 & -4 & -2 & 3 \\ 0 & 0 & 47 & 29 & -18 \\ 0 & 0 & 0 & 217 & 217\end{bmatrix}`$

F₄ → F₄/217:

$`\begin{bmatrix}1 & -2 & -7 & -6 & 0 \\ 0 & 1 & -4 & -2 & 3 \\ 0 & 0 & 47 & 29 & -18 \\ 0 & 0 & 0 & 1 & 1\end{bmatrix}`$

F₁ → F₁ + 6F₄; F₂ → F₂ + 2F₄; F₃ → F₃ − 29F₄:

$`\begin{bmatrix}1 & -2 & -7 & 0 & 6 \\ 0 & 1 & -4 & 0 & 5 \\ 0 & 0 & 47 & 0 & -47 \\ 0 & 0 & 0 & 1 & 1\end{bmatrix}`$

F₁ → 47F₁ + 7F₃; F₂ → 47F₂ + 4F₃:

$`\begin{bmatrix}47 & -94 & 0 & 0 & -47 \\ 0 & 47 & 0 & 0 & 47 \\ 0 & 0 & 47 & 0 & -47 \\ 0 & 0 & 0 & 1 & 1\end{bmatrix}`$

F₁ → F₁ + 2F₂:

$`\begin{bmatrix}47 & 0 & 0 & 0 & 47 \\ 0 & 47 & 0 & 0 & 47 \\ 0 & 0 & 47 & 0 & -47 \\ 0 & 0 & 0 & 1 & 1\end{bmatrix}`$

F₁ → F₁/47; F₂ → F₂/47; F₃ → F₃/47:

$`\begin{bmatrix}1 & 0 & 0 & 0 & 1 \\ 0 & 1 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 & -1 \\ 0 & 0 & 0 & 1 & 1\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`c_{1} = 1,\quad c_{2} = 1,\quad c_{3} = -1,\quad c_{4} = 1`$

**Verificación.** $`-1 + 2 \cdot 1 + 7 \cdot \left(-1\right) + 6 \cdot 1 = 0;`$ $`3 \cdot 1 + \left(-1\right) + 3 \cdot 1 = 5;`$ $`2 \cdot 1 + 4 \cdot 1 + \left(-1\right) + 1 = 6;`$ $`-1 + 4 \cdot \left(-1\right) + 2 \cdot 1 = -3.`$

</details>

---

### Ejercicio 5.4

Mostrá que no existen $`c_1,c_2,c_3`$ tales que $`c_1(1,0,-2,1)+c_2(2,0,1,2)`$ $`{}+c_3(1,-2,2,3)`$ $`=(1,0,1,0).`$

<details>
<summary><b>Ver solución</b></summary>

Cada coordenada da una ecuación. Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 2 & 1 & 1 \\ 0 & 0 & -2 & 0 \\ -2 & 1 & 2 & 1 \\ 1 & 2 & 3 & 0\end{bmatrix}`$

F₃ → F₃ + 2F₁; F₄ → F₄ − F₁:

$`\begin{bmatrix}1 & 2 & 1 & 1 \\ 0 & 0 & -2 & 0 \\ 0 & 5 & 4 & 3 \\ 0 & 0 & 2 & -1\end{bmatrix}`$

F₂ ↔ F₃:

$`\begin{bmatrix}1 & 2 & 1 & 1 \\ 0 & 5 & 4 & 3 \\ 0 & 0 & -2 & 0 \\ 0 & 0 & 2 & -1\end{bmatrix}`$

F₃ → F₃/(−2); F₄ → F₄ − 2F₃:

$`\begin{bmatrix}1 & 2 & 1 & 1 \\ 0 & 5 & 4 & 3 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & -1\end{bmatrix}`$

La fila 4 dice $`0 = -1,`$ que es imposible. **Sistema incompatible: no tiene solución.**

</details>

---

### Ejercicio 5.5

¿Cuáles de estos conjuntos son espacios vectoriales? Si alguno no lo es, decí qué propiedad falla.

**1)** Las ternas de números reales, con la suma usual y el producto $`\alpha(x,y,z)=(\alpha x,y,z).`$

**2)** Los pares $`(x,y)`$ con $`x\geq 0`$ y las operaciones usuales.

**3)** Las $`n`$-uplas de la forma $`(x,x,\dots,x)`$ con las operaciones usuales.

**4)** Los pares, con la suma $`(x,y)+(x^\prime,y^\prime)`$ $`=(x+x^\prime+1,\ y+y^\prime+1)`$ y el producto usual.

**5)** Las matrices $`\begin{bmatrix}a & 1 \\ 1 & b\end{bmatrix}`$ con las operaciones usuales.

**6)** Las matrices $`\begin{bmatrix}a & 0 \\ 0 & b\end{bmatrix}`$ con las operaciones usuales.

**7)** Las matrices $`\begin{bmatrix}a & a+b \\ a+b & b\end{bmatrix}`$ con las operaciones usuales.

<details>
<summary><b>Ver solución</b></summary>

**1)** **No.** Falla la distributividad respecto de la suma de números: $`(1+1)(0,1,0)=(0,1,0),`$ pero $`1(0,1,0)+1(0,1,0)=(0,2,0).`$

**2)** **No.** Faltan los opuestos: $`(1,0)`$ está en el conjunto, pero $`-(1,0)=(-1,0)`$ no.

**3)** **Sí.** La suma de dos de esas $`n`$-uplas y el producto por un número vuelven a tener todas las coordenadas iguales, y la nula está. Es la recta generada por $`(1,1,\dots,1).`$

**4)** **No.** Falla la distributividad: $`2\left((0,0)+(0,0)\right)=2(1,1)=(2,2),`$ pero $`2(0,0)+2(0,0)`$ $`=(0,0)+(0,0)`$ $`=(1,1).`$

**5)** **No.** La suma no queda adentro: al sumar dos de estas matrices, los unos pasan a ser doses. Tampoco está la matriz nula.

**6)** **Sí.** La suma de matrices diagonales y sus múltiplos son diagonales, y la nula también lo es.

**7)** **Sí.** Todas se escriben como $`a\begin{bmatrix}1 & 1 \\ 1 & 0\end{bmatrix} + b\begin{bmatrix}0 & 1 \\ 1 & 1\end{bmatrix},`$ así que son el subespacio generado por esas dos matrices.

</details>

---

### Ejercicio 5.6

¿Cuáles de estos conjuntos son subespacios de $`\mathbb{R}^3`$?

**1)** Los vectores $`(a,0,0).`$

**2)** Los vectores $`(a,1,1).`$

**3)** Los vectores $`(a,b,c)`$ con $`b=a+c.`$

**4)** Los vectores $`(a,b,c)`$ con $`b=a+c+1.`$

<details>
<summary><b>Ver solución</b></summary>

**1)** **Sí:** es la recta generada por $`(1,0,0).`$

**2)** **No:** no contiene al vector nulo.

**3)** **Sí:** son las soluciones de la ecuación homogénea $`a-b+c=0.`$ Es el plano generado por $`(1,1,0)`$ y $`(0,1,1).`$

**4)** **No:** con $`a=b=c=0`$ quedaría $`0=1,`$ así que no contiene al vector nulo.

</details>

---

### Ejercicio 5.7

¿Cuáles de estos conjuntos son subespacios de las matrices de $`2\times 2`$?

**1)** Las que tienen todas sus entradas enteras.

**2)** Las que cumplen $`a+d=0,`$ siendo $`a`$ y $`d`$ los elementos de la diagonal.

**3)** Las que tienen determinante cero.

<details>
<summary><b>Ver solución</b></summary>

**1)** **No:** al multiplicar por $`\frac{1}{2}`$ una matriz con un 1, aparece una entrada que no es entera.

**2)** **Sí:** la nula cumple la condición. Si $`a+d=0`$ y $`a^\prime+d^\prime=0,`$ la suma también da cero, y al multiplicar por un número sigue dando cero.

**3)** **No:** $`\begin{bmatrix}1 & 0 \\ 0 & 0\end{bmatrix} + \begin{bmatrix}0 & 0 \\ 0 & 1\end{bmatrix}`$ $`= \begin{bmatrix}1 & 0 \\ 0 & 1\end{bmatrix}.`$ Las dos primeras tienen determinante 0 y la suma tiene determinante 1.

</details>

---

### Ejercicio 5.8

¿Cuáles de estos vectores son combinación lineal de $`(1,-1,3)`$ y $`(2,4,0)`$?

**1)** $`(3,3,3)`$

**2)** $`(4,2,6)`$

**3)** $`(1,5,6)`$

**4)** $`(0,0,0)`$

<details>
<summary><b>Ver solución</b></summary>

Buscamos $`c_1`$ y $`c_2`$ tales que $`c_1(1,-1,3)+c_2(2,4,0)`$ dé el vector pedido.

**1)** Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 2 & 3 \\ -1 & 4 & 3 \\ 3 & 0 & 3\end{bmatrix}`$

F₂ → F₂ + F₁; F₃ → F₃ − 3F₁:

$`\begin{bmatrix}1 & 2 & 3 \\ 0 & 6 & 6 \\ 0 & -6 & -6\end{bmatrix}`$

F₂ → F₂/6; F₃ → F₃ + 6F₂:

$`\begin{bmatrix}1 & 2 & 3 \\ 0 & 1 & 1 \\ 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁ − 2F₂:

$`\begin{bmatrix}1 & 0 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 0\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`c_{1} = 1,\quad c_{2} = 1`$

**Entonces** (3, 3, 3) = (1, −1, 3) + (2, 4, 0).

**2)** Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 2 & 4 \\ -1 & 4 & 2 \\ 3 & 0 & 6\end{bmatrix}`$

F₂ → F₂ + F₁; F₃ → F₃ − 3F₁:

$`\begin{bmatrix}1 & 2 & 4 \\ 0 & 6 & 6 \\ 0 & -6 & -6\end{bmatrix}`$

F₂ → F₂/6; F₃ → F₃ + 6F₂:

$`\begin{bmatrix}1 & 2 & 4 \\ 0 & 1 & 1 \\ 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁ − 2F₂:

$`\begin{bmatrix}1 & 0 & 2 \\ 0 & 1 & 1 \\ 0 & 0 & 0\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`c_{1} = 2,\quad c_{2} = 1`$

**Entonces** (4, 2, 6) = 2·(1, −1, 3) + (2, 4, 0).

**3)** Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 2 & 1 \\ -1 & 4 & 5 \\ 3 & 0 & 6\end{bmatrix}`$

F₂ → F₂ + F₁; F₃ → F₃ − 3F₁:

$`\begin{bmatrix}1 & 2 & 1 \\ 0 & 6 & 6 \\ 0 & -6 & 3\end{bmatrix}`$

F₂ → F₂/6; F₃ → F₃ + 6F₂:

$`\begin{bmatrix}1 & 2 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 9\end{bmatrix}`$

La fila 3 dice $`0 = 9,`$ que es imposible. **Sistema incompatible: no tiene solución.** El vector **no** es combinación lineal de los dados.

**4)** Sí: el vector nulo es siempre combinación lineal, con todos los coeficientes iguales a cero.

</details>

---

### Ejercicio 5.9

Escribí cada vector como combinación lineal de $`(2,1,4),`$ $`(1,-1,3)`$ y $`(3,2,5).`$

**a)** $`(5,9,5)`$

**b)** $`(2,0,6)`$

**c)** $`(0,0,0)`$

**d)** $`(2,2,3)`$

<details>
<summary><b>Ver solución</b></summary>

**a)** Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}2 & 1 & 3 & 5 \\ 1 & -1 & 2 & 9 \\ 4 & 3 & 5 & 5\end{bmatrix}`$

F₁ ↔ F₂; F₂ → F₂ − 2F₁; F₃ → F₃ − 4F₁:

$`\begin{bmatrix}1 & -1 & 2 & 9 \\ 0 & 3 & -1 & -13 \\ 0 & 7 & -3 & -31\end{bmatrix}`$

F₃ → 3F₃ − 7F₂:

$`\begin{bmatrix}1 & -1 & 2 & 9 \\ 0 & 3 & -1 & -13 \\ 0 & 0 & -2 & -2\end{bmatrix}`$

F₃ → F₃/(−2):

$`\begin{bmatrix}1 & -1 & 2 & 9 \\ 0 & 3 & -1 & -13 \\ 0 & 0 & 1 & 1\end{bmatrix}`$

F₁ → F₁ − 2F₃; F₂ → F₂ + F₃:

$`\begin{bmatrix}1 & -1 & 0 & 7 \\ 0 & 3 & 0 & -12 \\ 0 & 0 & 1 & 1\end{bmatrix}`$

F₁ → 3F₁ + F₂:

$`\begin{bmatrix}3 & 0 & 0 & 9 \\ 0 & 3 & 0 & -12 \\ 0 & 0 & 1 & 1\end{bmatrix}`$

F₁ → F₁/3; F₂ → F₂/3:

$`\begin{bmatrix}1 & 0 & 0 & 3 \\ 0 & 1 & 0 & -4 \\ 0 & 0 & 1 & 1\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`c_{1} = 3,\quad c_{2} = -4,\quad c_{3} = 1`$

**Entonces** (5, 9, 5) = 3·(2, 1, 4) − 4·(1, −1, 3) + (3, 2, 5).

**b)** Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}2 & 1 & 3 & 2 \\ 1 & -1 & 2 & 0 \\ 4 & 3 & 5 & 6\end{bmatrix}`$

F₁ ↔ F₂; F₂ → F₂ − 2F₁; F₃ → F₃ − 4F₁:

$`\begin{bmatrix}1 & -1 & 2 & 0 \\ 0 & 3 & -1 & 2 \\ 0 & 7 & -3 & 6\end{bmatrix}`$

F₃ → 3F₃ − 7F₂:

$`\begin{bmatrix}1 & -1 & 2 & 0 \\ 0 & 3 & -1 & 2 \\ 0 & 0 & -2 & 4\end{bmatrix}`$

F₃ → F₃/(−2):

$`\begin{bmatrix}1 & -1 & 2 & 0 \\ 0 & 3 & -1 & 2 \\ 0 & 0 & 1 & -2\end{bmatrix}`$

F₁ → F₁ − 2F₃; F₂ → F₂ + F₃:

$`\begin{bmatrix}1 & -1 & 0 & 4 \\ 0 & 3 & 0 & 0 \\ 0 & 0 & 1 & -2\end{bmatrix}`$

F₁ → 3F₁ + F₂:

$`\begin{bmatrix}3 & 0 & 0 & 12 \\ 0 & 3 & 0 & 0 \\ 0 & 0 & 1 & -2\end{bmatrix}`$

F₁ → F₁/3; F₂ → F₂/3:

$`\begin{bmatrix}1 & 0 & 0 & 4 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & -2\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`c_{1} = 4,\quad c_{2} = 0,\quad c_{3} = -2`$

**Entonces** (2, 0, 6) = 4·(2, 1, 4) − 2·(3, 2, 5).

**c)** Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}2 & 1 & 3 & 0 \\ 1 & -1 & 2 & 0 \\ 4 & 3 & 5 & 0\end{bmatrix}`$

F₁ ↔ F₂; F₂ → F₂ − 2F₁; F₃ → F₃ − 4F₁:

$`\begin{bmatrix}1 & -1 & 2 & 0 \\ 0 & 3 & -1 & 0 \\ 0 & 7 & -3 & 0\end{bmatrix}`$

F₃ → 3F₃ − 7F₂:

$`\begin{bmatrix}1 & -1 & 2 & 0 \\ 0 & 3 & -1 & 0 \\ 0 & 0 & -2 & 0\end{bmatrix}`$

F₃ → F₃/(−2):

$`\begin{bmatrix}1 & -1 & 2 & 0 \\ 0 & 3 & -1 & 0 \\ 0 & 0 & 1 & 0\end{bmatrix}`$

F₁ → F₁ − 2F₃; F₂ → F₂ + F₃:

$`\begin{bmatrix}1 & -1 & 0 & 0 \\ 0 & 3 & 0 & 0 \\ 0 & 0 & 1 & 0\end{bmatrix}`$

F₁ → 3F₁ + F₂:

$`\begin{bmatrix}3 & 0 & 0 & 0 \\ 0 & 3 & 0 & 0 \\ 0 & 0 & 1 & 0\end{bmatrix}`$

F₁ → F₁/3; F₂ → F₂/3:

$`\begin{bmatrix}1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`c_{1} = 0,\quad c_{2} = 0,\quad c_{3} = 0`$

Es combinación lineal con todos los coeficientes iguales a cero.

**d)** Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}2 & 1 & 3 & 2 \\ 1 & -1 & 2 & 2 \\ 4 & 3 & 5 & 3\end{bmatrix}`$

F₁ ↔ F₂; F₂ → F₂ − 2F₁; F₃ → F₃ − 4F₁:

$`\begin{bmatrix}1 & -1 & 2 & 2 \\ 0 & 3 & -1 & -2 \\ 0 & 7 & -3 & -5\end{bmatrix}`$

F₃ → 3F₃ − 7F₂:

$`\begin{bmatrix}1 & -1 & 2 & 2 \\ 0 & 3 & -1 & -2 \\ 0 & 0 & -2 & -1\end{bmatrix}`$

F₃ → −F₃:

$`\begin{bmatrix}1 & -1 & 2 & 2 \\ 0 & 3 & -1 & -2 \\ 0 & 0 & 2 & 1\end{bmatrix}`$

F₁ → F₁ − F₃; F₂ → 2F₂ + F₃:

$`\begin{bmatrix}1 & -1 & 0 & 1 \\ 0 & 6 & 0 & -3 \\ 0 & 0 & 2 & 1\end{bmatrix}`$

F₁ → 6F₁ + F₂:

$`\begin{bmatrix}6 & 0 & 0 & 3 \\ 0 & 6 & 0 & -3 \\ 0 & 0 & 2 & 1\end{bmatrix}`$

F₁ → F₁/6; F₂ → F₂/6; F₃ → F₃/2:

$`\begin{bmatrix}1 & 0 & 0 & \frac{1}{2} \\ 0 & 1 & 0 & - \frac{1}{2} \\ 0 & 0 & 1 & \frac{1}{2}\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`c_{1} = \frac{1}{2},\quad c_{2} = - \frac{1}{2},\quad c_{3} = \frac{1}{2}`$

**Entonces** (2, 2, 3) = (1/2)·(2, 1, 4) − (1/2)·(1, −1, 3) + (1/2)·(3, 2, 5).

</details>

---

### Ejercicio 5.10

¿Cuáles de las matrices de abajo son combinación lineal de $`A = \begin{bmatrix}1 & 2 \\ -1 & 3\end{bmatrix},`$ $`B = \begin{bmatrix}0 & 1 \\ 2 & 4\end{bmatrix}`$ y $`C = \begin{bmatrix}4 & -2 \\ 0 & -2\end{bmatrix}`$?

**a)** $`\begin{bmatrix}6 & 3 \\ 0 & 8\end{bmatrix}`$

**b)** $`\begin{bmatrix}-1 & 7 \\ 5 & 1\end{bmatrix}`$

**c)** $`\begin{bmatrix}0 & 0 \\ 0 & 0\end{bmatrix}`$

**d)** $`\begin{bmatrix}6 & -1 \\ -8 & -8\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

Cada entrada de la matriz da una ecuación. Las leemos por filas: por ejemplo, $`A`$ pasa a ser la columna $`1,2,-1,3.`$

**a)** Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 0 & 4 & 6 \\ 2 & 1 & -2 & 3 \\ -1 & 2 & 0 & 0 \\ 3 & 4 & -2 & 8\end{bmatrix}`$

F₂ → F₂ − 2F₁; F₃ → F₃ + F₁; F₄ → F₄ − 3F₁:

$`\begin{bmatrix}1 & 0 & 4 & 6 \\ 0 & 1 & -10 & -9 \\ 0 & 2 & 4 & 6 \\ 0 & 4 & -14 & -10\end{bmatrix}`$

F₃ → F₃ − 2F₂; F₄ → F₄ − 4F₂:

$`\begin{bmatrix}1 & 0 & 4 & 6 \\ 0 & 1 & -10 & -9 \\ 0 & 0 & 24 & 24 \\ 0 & 0 & 26 & 26\end{bmatrix}`$

F₃ → F₃/24; F₄ → F₄ − 26F₃:

$`\begin{bmatrix}1 & 0 & 4 & 6 \\ 0 & 1 & -10 & -9 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁ − 4F₃; F₂ → F₂ + 10F₃:

$`\begin{bmatrix}1 & 0 & 0 & 2 \\ 0 & 1 & 0 & 1 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`c_{1} = 2,\quad c_{2} = 1,\quad c_{3} = 1`$

**Entonces** la matriz = 2A + B + C.

**b)** Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 0 & 4 & -1 \\ 2 & 1 & -2 & 7 \\ -1 & 2 & 0 & 5 \\ 3 & 4 & -2 & 1\end{bmatrix}`$

F₂ → F₂ − 2F₁; F₃ → F₃ + F₁; F₄ → F₄ − 3F₁:

$`\begin{bmatrix}1 & 0 & 4 & -1 \\ 0 & 1 & -10 & 9 \\ 0 & 2 & 4 & 4 \\ 0 & 4 & -14 & 4\end{bmatrix}`$

F₃ → F₃ − 2F₂; F₄ → F₄ − 4F₂:

$`\begin{bmatrix}1 & 0 & 4 & -1 \\ 0 & 1 & -10 & 9 \\ 0 & 0 & 24 & -14 \\ 0 & 0 & 26 & -32\end{bmatrix}`$

F₃ → F₃/2; F₄ → 6F₄ − 13F₃:

$`\begin{bmatrix}1 & 0 & 4 & -1 \\ 0 & 1 & -10 & 9 \\ 0 & 0 & 12 & -7 \\ 0 & 0 & 0 & -101\end{bmatrix}`$

La fila 4 dice $`0 = -101,`$ que es imposible. **Sistema incompatible: no tiene solución.** La matriz **no** es combinación lineal de A, B y C.

**c)** Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 0 & 4 & 0 \\ 2 & 1 & -2 & 0 \\ -1 & 2 & 0 & 0 \\ 3 & 4 & -2 & 0\end{bmatrix}`$

F₂ → F₂ − 2F₁; F₃ → F₃ + F₁; F₄ → F₄ − 3F₁:

$`\begin{bmatrix}1 & 0 & 4 & 0 \\ 0 & 1 & -10 & 0 \\ 0 & 2 & 4 & 0 \\ 0 & 4 & -14 & 0\end{bmatrix}`$

F₃ → F₃ − 2F₂; F₄ → F₄ − 4F₂:

$`\begin{bmatrix}1 & 0 & 4 & 0 \\ 0 & 1 & -10 & 0 \\ 0 & 0 & 24 & 0 \\ 0 & 0 & 26 & 0\end{bmatrix}`$

F₃ → F₃/24; F₄ → F₄ − 26F₃:

$`\begin{bmatrix}1 & 0 & 4 & 0 \\ 0 & 1 & -10 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁ − 4F₃; F₂ → F₂ + 10F₃:

$`\begin{bmatrix}1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`c_{1} = 0,\quad c_{2} = 0,\quad c_{3} = 0`$

Es combinación lineal con todos los coeficientes iguales a cero.

**d)** Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 0 & 4 & 6 \\ 2 & 1 & -2 & -1 \\ -1 & 2 & 0 & -8 \\ 3 & 4 & -2 & -8\end{bmatrix}`$

F₂ → F₂ − 2F₁; F₃ → F₃ + F₁; F₄ → F₄ − 3F₁:

$`\begin{bmatrix}1 & 0 & 4 & 6 \\ 0 & 1 & -10 & -13 \\ 0 & 2 & 4 & -2 \\ 0 & 4 & -14 & -26\end{bmatrix}`$

F₃ → F₃ − 2F₂; F₄ → F₄ − 4F₂:

$`\begin{bmatrix}1 & 0 & 4 & 6 \\ 0 & 1 & -10 & -13 \\ 0 & 0 & 24 & 24 \\ 0 & 0 & 26 & 26\end{bmatrix}`$

F₃ → F₃/24; F₄ → F₄ − 26F₃:

$`\begin{bmatrix}1 & 0 & 4 & 6 \\ 0 & 1 & -10 & -13 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁ − 4F₃; F₂ → F₂ + 10F₃:

$`\begin{bmatrix}1 & 0 & 0 & 2 \\ 0 & 1 & 0 & -3 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`c_{1} = 2,\quad c_{2} = -3,\quad c_{3} = 1`$

**Entonces** la matriz = 2A − 3B + C.

</details>

---

## Independencia lineal

### Ejercicio 5.11

Explicá sin hacer cuentas por qué son linealmente dependientes:

**1)** $`(1,2)`$ y $`(-3,-6)`$

**2)** $`(1,2),`$ $`(5,2)`$ y $`(0,5)`$

**3)** $`\begin{bmatrix}1 & 3 \\ 2 & 0\end{bmatrix}`$ y $`\begin{bmatrix}-1 & -3 \\ -2 & 0\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**1)** El segundo es $`-3`$ por el primero.

**2)** Son tres vectores en un espacio de dimensión 2: como mucho dos pueden ser independientes.

**3)** La segunda matriz es la opuesta de la primera.

</details>

---

### Ejercicio 5.12

¿Cuáles de estos conjuntos de $`\mathbb{R}^3`$ son linealmente dependientes?

**1)** $`(2,\ -1,\ 4),`$ $`(3,\ 6,\ 2),`$ $`(2,\ 10,\ -4)`$

**2)** $`(3,\ 1,\ 1),`$ $`(2,\ -1,\ 5),`$ $`(4,\ 0,\ -3)`$

**3)** $`(6,\ 0,\ -1),`$ $`(1,\ 1,\ 4)`$

**4)** $`(1,\ 3,\ 3),`$ $`(0,\ 1,\ 4),`$ $`(5,\ 6,\ 3),`$ $`(7,\ 2,\ -1)`$

<details>
<summary><b>Ver solución</b></summary>

Ponemos los vectores como columnas y reducimos. Son LI cuando hay un pivote por columna.

**1)** $`\begin{bmatrix}2 & 3 & 2 \\ -1 & 6 & 10 \\ 4 & 2 & -4\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}.`$ Hay 3 pivotes para 3 vectores: son **linealmente independientes (LI)**.

**2)** $`\begin{bmatrix}3 & 2 & 4 \\ 1 & -1 & 0 \\ 1 & 5 & -3\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}.`$ Hay 3 pivotes para 3 vectores: son **linealmente independientes (LI)**.

**3)** $`\begin{bmatrix}6 & 1 \\ 0 & 1 \\ -1 & 4\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 \\ 0 & 1 \\ 0 & 0\end{bmatrix}.`$ Hay 2 pivotes para 2 vectores: son **linealmente independientes (LI)**.

**4)** $`\begin{bmatrix}1 & 0 & 5 & 7 \\ 3 & 1 & 6 & 2 \\ 3 & 4 & 3 & -1\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & - \frac{17}{4} \\ 0 & 1 & 0 & \frac{5}{4} \\ 0 & 0 & 1 & \frac{9}{4}\end{bmatrix}.`$ Hay 3 pivotes para 4 vectores: son **linealmente dependientes (LD)**. Por ejemplo, 17v₁ − 5v₂ − 9v₃ + 4v₄ = 0.

**Solo el cuarto es dependiente.** Se podía anticipar: son cuatro vectores en dimensión 3.

</details>

---

### Ejercicio 5.13

¿Cuáles de estos conjuntos de $`\mathbb{R}^4`$ son linealmente dependientes?

**1)** $`(1,\ 2,\ 1,\ -2),`$ $`(0,\ -2,\ -2,\ 0),`$ $`(0,\ 2,\ 3,\ 1),`$ $`(3,\ 0,\ -3,\ 6)`$

**2)** $`(4,\ -4,\ 8,\ 0),`$ $`(2,\ 2,\ 4,\ 0),`$ $`(6,\ 0,\ 0,\ 2),`$ $`(6,\ 3,\ -3,\ 0)`$

**3)** $`(4,\ 4,\ 0,\ 0),`$ $`(0,\ 0,\ 6,\ 6),`$ $`(-5,\ 0,\ 5,\ 5)`$

**4)** $`(3,\ 0,\ 4,\ 1),`$ $`(6,\ 2,\ -1,\ 2),`$ $`(-3,\ 7,\ 8,\ 3)`$

<details>
<summary><b>Ver solución</b></summary>

Ponemos los vectores como columnas y reducimos. Son LI cuando hay un pivote por columna.

**1)** $`\begin{bmatrix}1 & 0 & 0 & 3 \\ 2 & -2 & 2 & 0 \\ 1 & -2 & 3 & -3 \\ -2 & 0 & 1 & 6\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}.`$ Hay 4 pivotes para 4 vectores: son **linealmente independientes (LI)**.

**2)** $`\begin{bmatrix}4 & 2 & 6 & 6 \\ -4 & 2 & 0 & 3 \\ 8 & 4 & 0 & -3 \\ 0 & 0 & 2 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}.`$ Hay 4 pivotes para 4 vectores: son **linealmente independientes (LI)**.

**3)** $`\begin{bmatrix}4 & 0 & -5 \\ 4 & 0 & 0 \\ 0 & 6 & 5 \\ 0 & 6 & 5\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0\end{bmatrix}.`$ Hay 3 pivotes para 3 vectores: son **linealmente independientes (LI)**.

**4)** $`\begin{bmatrix}3 & 6 & -3 \\ 0 & 2 & 7 \\ 4 & -1 & 8 \\ 1 & 2 & 3\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0\end{bmatrix}.`$ Hay 3 pivotes para 3 vectores: son **linealmente independientes (LI)**.

**Ninguno es dependiente.**

</details>

---

### Ejercicio 5.14

Decidí si cada conjunto es LI o LD.

**1)** $`(3,\ 1,\ 1),`$ $`(2,\ -1,\ 5),`$ $`(4,\ 0,\ -3)`$

**2)** $`\begin{bmatrix}4 & -2 \\ 0 & 1\end{bmatrix},`$ $`\begin{bmatrix}-2 & 1 \\ 0 & 1\end{bmatrix},`$ $`\begin{bmatrix}0 & 0 \\ 0 & -2\end{bmatrix}`$

**3)** $`\begin{bmatrix}1 & 2 & 0 \\ 3 & 0 & 0\end{bmatrix},`$ $`\begin{bmatrix}2 & 0 & 0 \\ 4 & 0 & 0\end{bmatrix},`$ $`\begin{bmatrix}0 & 1 & 0 \\ 0 & 0 & 0\end{bmatrix}`$

**4)** $`(1,1),`$ $`(2,2)`$

<details>
<summary><b>Ver solución</b></summary>

Ponemos cada vector como columna. A las matrices las leemos por filas, y llamamos v₁, v₂, v₃ a los elementos en el orden dado.

**1)** $`\begin{bmatrix}3 & 2 & 4 \\ 1 & -1 & 0 \\ 1 & 5 & -3\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}.`$ Hay 3 pivotes para 3 vectores: son **linealmente independientes (LI)**.

**2)** $`\begin{bmatrix}4 & -2 & 0 \\ -2 & 1 & 0 \\ 0 & 0 & 0 \\ 1 & 1 & -2\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & - \frac{2}{3} \\ 0 & 1 & - \frac{4}{3} \\ 0 & 0 & 0 \\ 0 & 0 & 0\end{bmatrix}.`$ Hay 2 pivotes para 3 vectores: son **linealmente dependientes (LD)**. Por ejemplo, 2v₁ + 4v₂ + 3v₃ = 0.

**3)** $`\begin{bmatrix}1 & 2 & 0 \\ 2 & 0 & 1 \\ 0 & 0 & 0 \\ 3 & 4 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0\end{bmatrix}.`$ Hay 3 pivotes para 3 vectores: son **linealmente independientes (LI)**.

**4)** $`\begin{bmatrix}1 & 2 \\ 1 & 2\end{bmatrix}`$ → $`\begin{bmatrix}1 & 2 \\ 0 & 0\end{bmatrix}.`$ Hay 1 pivote para 2 vectores: son **linealmente dependientes (LD)**. Por ejemplo, 2v₁ − v₂ = 0.

</details>

---

### Ejercicio 5.15

¿Están los tres vectores en un mismo **plano** que pasa por el origen?

**1)** $`(1,\ 0,\ -2),`$ $`(3,\ 1,\ 2),`$ $`(1,\ -1,\ 0)`$

**2)** $`(2,\ -1,\ 4),`$ $`(4,\ 2,\ 3),`$ $`(2,\ 7,\ -6)`$

<details>
<summary><b>Ver solución</b></summary>

Están en un mismo plano si el subespacio que generan tiene dimensión 2 o menos.

**1)** $`\begin{bmatrix}1 & 3 & 1 \\ 0 & 1 & -1 \\ -2 & 2 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}.`$ El rango es 3: **no**, generan todo el espacio.

**2)** $`\begin{bmatrix}2 & 4 & 2 \\ -1 & 2 & 7 \\ 4 & 3 & -6\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & -3 \\ 0 & 1 & 2 \\ 0 & 0 & 0\end{bmatrix}.`$ El rango es 2: **sí**, están en un mismo plano.

En el segundo, la reducida muestra que el tercer vector es $`-3`$ por el primero más 2 por el segundo.

</details>

---

### Ejercicio 5.16

¿Están los tres vectores en una misma **recta** que pasa por el origen?

**1)** $`(3,\ -6,\ 9),`$ $`(2,\ -4,\ 6),`$ $`(1,\ 1,\ 1)`$

**2)** $`(2,\ -1,\ 4),`$ $`(4,\ 2,\ 3),`$ $`(2,\ 7,\ 6)`$

**3)** $`(4,\ 6,\ 8),`$ $`(2,\ 3,\ 4),`$ $`(-2,\ -3,\ -4)`$

<details>
<summary><b>Ver solución</b></summary>

Están en una misma recta si todos son múltiplos de uno, es decir, si el rango es 1.

**1)** $`\begin{bmatrix}3 & 2 & 1 \\ -6 & -4 & 1 \\ 9 & 6 & 1\end{bmatrix}`$ → $`\begin{bmatrix}1 & \frac{2}{3} & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0\end{bmatrix}.`$ El rango es 2: **no**.

**2)** $`\begin{bmatrix}2 & 4 & 2 \\ -1 & 2 & 7 \\ 4 & 3 & 6\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}.`$ El rango es 3: **no**.

**3)** $`\begin{bmatrix}4 & 2 & -2 \\ 6 & 3 & -3 \\ 8 & 4 & -4\end{bmatrix}`$ → $`\begin{bmatrix}1 & \frac{1}{2} & - \frac{1}{2} \\ 0 & 0 & 0 \\ 0 & 0 & 0\end{bmatrix}.`$ El rango es 1: **sí**, están en una misma recta.

En el primero, los dos primeros vectores son proporcionales, pero $`(1,1,1)`$ no.

</details>

---

### Ejercicio 5.17

¿Para qué valores de $`\alpha`$ son linealmente dependientes $`u=\left(\alpha,-\frac{1}{2},-\frac{1}{2}\right),`$ $`v=\left(-\frac{1}{2},\alpha,\frac{1}{2}\right)`$ y $`w=\left(-\frac{1}{2},-\frac{1}{2},\alpha\right)`$?

<details>
<summary><b>Ver solución</b></summary>

Tres vectores del espacio son dependientes cuando el determinante que forman es cero.

$`\begin{vmatrix}\alpha & - \frac{1}{2} & - \frac{1}{2} \\ - \frac{1}{2} & \alpha & - \frac{1}{2} \\ - \frac{1}{2} & \frac{1}{2} & \alpha\end{vmatrix}`$ $`= \alpha^3 - \frac{\alpha}{4}`$ $`= \alpha\left(\alpha^2 - \frac{1}{4}\right)`$

Se anula para **α = 0, α = 1/2 y α = −1/2**.

</details>

---

### Ejercicio 5.18

¿Pertenece $`(2,14,-3,7)`$ al subespacio generado por $`(1,4,-5,2)`$ y $`(1,2,3,1)`$?

<details>
<summary><b>Ver solución</b></summary>

Buscamos si es combinación lineal de los generadores. Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 1 & 2 \\ 4 & 2 & 14 \\ -5 & 3 & -3 \\ 2 & 1 & 7\end{bmatrix}`$

F₂ → F₂ − 4F₁; F₃ → F₃ + 5F₁; F₄ → F₄ − 2F₁:

$`\begin{bmatrix}1 & 1 & 2 \\ 0 & -2 & 6 \\ 0 & 8 & 7 \\ 0 & -1 & 3\end{bmatrix}`$

F₂ ↔ F₄; F₂ → −F₂; F₃ → F₃ − 8F₂; F₄ → F₄ + 2F₂:

$`\begin{bmatrix}1 & 1 & 2 \\ 0 & 1 & -3 \\ 0 & 0 & 31 \\ 0 & 0 & 0\end{bmatrix}`$

La fila 3 dice $`0 = 31,`$ que es imposible. **Sistema incompatible: no tiene solución.** El vector **no** es combinación lineal de los dados. **No pertenece.**

</details>

---

### Ejercicio 5.19

Hallá los valores de $`\alpha`$ para que $`(3,\alpha-3,2\alpha)`$ pertenezca al subespacio generado por $`(2,0,4)`$ y $`(1,0,2).`$

<details>
<summary><b>Ver solución</b></summary>

El primer generador es el doble del segundo, así que el subespacio es la recta formada por los múltiplos $`c(1,0,2)=(c,0,2c).`$

Igualamos: $`c=3;`$ $`\alpha-3=0;`$ $`2\alpha=2c=6.`$ Las dos últimas dan lo mismo: **α = 3**.

</details>

---

## Base y dimensión

### Ejercicio 5.20

Explicá sin hacer cuentas por qué no son bases del espacio indicado.

**a)** $`(1,2),`$ $`(0,3),`$ $`(2,7)`$ para $`\mathbb{R}^2`$

**b)** $`(-1,3,2),`$ $`(6,1,1)`$ para $`\mathbb{R}^3`$

**c)** $`1+x+x^2,`$ $`x-1`$ para los polinomios de grado 2 o menos

**d)** $`\begin{bmatrix}1 & 1 \\ 2 & 3\end{bmatrix},`$ $`\begin{bmatrix}6 & 0 \\ -1 & 4\end{bmatrix},`$ $`\begin{bmatrix}3 & 0 \\ 1 & 7\end{bmatrix},`$ $`\begin{bmatrix}5 & 1 \\ 4 & 2\end{bmatrix},`$ $`\begin{bmatrix}7 & 1 \\ 2 & 9\end{bmatrix}`$ para las matrices de $`2\times 2`$

<details>
<summary><b>Ver solución</b></summary>

Todas las bases de un espacio tienen la misma cantidad de vectores: su dimensión.

**a)** La dimensión es 2 y hay **3 vectores**: sobran, son dependientes.

**b)** La dimensión es 3 y hay **2 vectores**: faltan, no generan todo.

**c)** La dimensión es 3 (una base es $`1,x,x^2`$) y hay **2 polinomios**: faltan.

**d)** La dimensión es 4 y hay **5 matrices**: sobran.

</details>

---

### Ejercicio 5.21

¿Cuáles de estos conjuntos son bases de $`\mathbb{R}^2`$?

**a)** $`(2,\ 1),`$ $`(3,\ 0)`$

**b)** $`(4,\ 1),`$ $`(-7,\ -8)`$

**c)** $`(0,\ 0),`$ $`(1,\ 3)`$

**d)** $`(3,\ 9),`$ $`(-4,\ -12)`$

<details>
<summary><b>Ver solución</b></summary>

Hay 2 vectores en dimensión 2, así que alcanza con ver si son independientes. Lo son cuando el determinante no es cero.

**a)** $`\begin{vmatrix}2 & 3 \\ 1 & 0\end{vmatrix} = -3.`$ **Es base.**

**b)** $`\begin{vmatrix}4 & -7 \\ 1 & -8\end{vmatrix} = -25.`$ **Es base.**

**c)** $`\begin{vmatrix}0 & 1 \\ 0 & 3\end{vmatrix} = 0.`$ **No es base.**

**d)** $`\begin{vmatrix}3 & -4 \\ 9 & -12\end{vmatrix} = 0.`$ **No es base.**

</details>

---

### Ejercicio 5.22

¿Cuáles de estos conjuntos son bases de $`\mathbb{R}^3`$?

**a)** $`(1,\ 0,\ 0),`$ $`(2,\ 2,\ 0),`$ $`(3,\ 3,\ 3)`$

**b)** $`(3,\ 1,\ -4),`$ $`(2,\ 5,\ 6),`$ $`(1,\ 4,\ 8)`$

**c)** $`(2,\ -3,\ 1),`$ $`(4,\ 1,\ 1),`$ $`(0,\ -7,\ 1)`$

**d)** $`(1,\ 6,\ 4),`$ $`(2,\ 4,\ -1),`$ $`(-1,\ 2,\ 5)`$

<details>
<summary><b>Ver solución</b></summary>

Hay 3 vectores en dimensión 3, así que alcanza con ver si son independientes. Lo son cuando el determinante no es cero.

**a)** $`\begin{vmatrix}1 & 2 & 3 \\ 0 & 2 & 3 \\ 0 & 0 & 3\end{vmatrix} = 6.`$ **Es base.**

**b)** $`\begin{vmatrix}3 & 2 & 1 \\ 1 & 5 & 4 \\ -4 & 6 & 8\end{vmatrix} = 26.`$ **Es base.**

**c)** $`\begin{vmatrix}2 & 4 & 0 \\ -3 & 1 & -7 \\ 1 & 1 & 1\end{vmatrix} = 0.`$ **No es base.**

**d)** $`\begin{vmatrix}1 & 2 & -1 \\ 6 & 4 & 2 \\ 4 & -1 & 5\end{vmatrix} = 0.`$ **No es base.**

</details>

---

### Ejercicio 5.23

Mostrá que estas matrices forman una base de las matrices de $`2\times 2.`$

$`\begin{bmatrix}3 & 6 \\ 3 & -6\end{bmatrix},`$ $`\begin{bmatrix}0 & -1 \\ -1 & 0\end{bmatrix},`$ $`\begin{bmatrix}0 & -8 \\ -12 & -4\end{bmatrix},`$ $`\begin{bmatrix}1 & 0 \\ -1 & 2\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

Leemos cada matriz por filas y la ponemos como columna.

$`\begin{bmatrix}3 & 0 & 0 & 1 \\ 6 & -1 & -8 & 0 \\ 3 & -1 & -12 & -1 \\ -6 & 0 & -4 & 2\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}.`$ Hay 4 pivotes para 4 vectores: son **linealmente independientes (LI)**. El espacio tiene dimensión 4 y son cuatro matrices independientes: **forman una base**.

</details>

---

### Ejercicio 5.24

Hallá la dimensión y una base del espacio de soluciones de

$`x_{1} + x_{2} - x_{3} = 0;`$ $`-2 x_{1} - x_{2} + 2 x_{3} = 0;`$ $`-x_{1} + x_{3} = 0`$

<details>
<summary><b>Ver solución</b></summary>

Reducimos la matriz de coeficientes:

$`\begin{bmatrix}1 & 1 & -1 \\ -2 & -1 & 2 \\ -1 & 0 & 1\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & -1 \\ 0 & 1 & 0 \\ 0 & 0 & 0\end{bmatrix}.`$

El rango es 2 y hay 3 incógnitas, así que la **dimensión es 3 − 2 = 1**. **Base:** {(1, 0, 1)}.

</details>

---

### Ejercicio 5.25

Hallá la dimensión y una base del espacio de soluciones de

$`3 x_{1} + x_{2} + x_{3} + x_{4} = 0;`$ $`5 x_{1} - x_{2} + x_{3} - x_{4} = 0`$

<details>
<summary><b>Ver solución</b></summary>

Reducimos la matriz de coeficientes:

$`\begin{bmatrix}3 & 1 & 1 & 1 \\ 5 & -1 & 1 & -1\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & \frac{1}{4} & 0 \\ 0 & 1 & \frac{1}{4} & 1\end{bmatrix}.`$

El rango es 2 y hay 4 incógnitas, así que la **dimensión es 4 − 2 = 2**. **Base:** {(1, 1, −4, 0), (0, 1, 0, −1)}.

</details>

---

### Ejercicio 5.26

Hallá la dimensión y una base del espacio de soluciones de

$`x_{1} - 4 x_{2} + 3 x_{3} - x_{4} = 0;`$ $`2 x_{1} - 8 x_{2} + 6 x_{3} - 2 x_{4} = 0`$

<details>
<summary><b>Ver solución</b></summary>

Reducimos la matriz de coeficientes:

$`\begin{bmatrix}1 & -4 & 3 & -1 \\ 2 & -8 & 6 & -2\end{bmatrix}`$ → $`\begin{bmatrix}1 & -4 & 3 & -1 \\ 0 & 0 & 0 & 0\end{bmatrix}.`$

El rango es 1 y hay 4 incógnitas, así que la **dimensión es 4 − 1 = 3**. **Base:** {(4, 1, 0, 0), (3, 0, −1, 0), (1, 0, 0, 1)}.

</details>

---

### Ejercicio 5.27

Hallá la dimensión y una base del espacio de soluciones de

$`x_{1} - 3 x_{2} + x_{3} = 0;`$ $`2 x_{1} - 6 x_{2} + 2 x_{3} = 0;`$ $`3 x_{1} - 9 x_{2} + 3 x_{3} = 0`$

<details>
<summary><b>Ver solución</b></summary>

Reducimos la matriz de coeficientes:

$`\begin{bmatrix}1 & -3 & 1 \\ 2 & -6 & 2 \\ 3 & -9 & 3\end{bmatrix}`$ → $`\begin{bmatrix}1 & -3 & 1 \\ 0 & 0 & 0 \\ 0 & 0 & 0\end{bmatrix}.`$

El rango es 1 y hay 3 incógnitas, así que la **dimensión es 3 − 1 = 2**. **Base:** {(3, 1, 0), (1, 0, −1)}.

</details>

---

### Ejercicio 5.28

Hallá la dimensión y una base del espacio de soluciones de

$`2 x_{1} + x_{2} + 3 x_{3} = 0;`$ $`x_{1} + 5 x_{3} = 0;`$ $`x_{2} + x_{3} = 0`$

<details>
<summary><b>Ver solución</b></summary>

Reducimos la matriz de coeficientes:

$`\begin{bmatrix}2 & 1 & 3 \\ 1 & 0 & 5 \\ 0 & 1 & 1\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}.`$

El rango es 3 y hay 3 incógnitas, así que la **dimensión es 3 − 3 = 0**. La única solución es el vector nulo, por eso la base es vacía.

</details>

---

### Ejercicio 5.29

Hallá la dimensión y una base del espacio de soluciones de

$`x + y + z = 0;`$ $`3 x + 2 y - 2 z = 0;`$ $`4 x + 3 y - z = 0;`$ $`6 x + 5 y + z = 0`$

<details>
<summary><b>Ver solución</b></summary>

Reducimos la matriz de coeficientes:

$`\begin{bmatrix}1 & 1 & 1 \\ 3 & 2 & -2 \\ 4 & 3 & -1 \\ 6 & 5 & 1\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & -4 \\ 0 & 1 & 5 \\ 0 & 0 & 0 \\ 0 & 0 & 0\end{bmatrix}.`$

El rango es 2 y hay 3 incógnitas, así que la **dimensión es 3 − 2 = 1**. **Base:** {(4, −5, 1)}.

</details>

---

### Ejercicio 5.30

Hallá una base de cada subespacio de $`\mathbb{R}^3.`$

**a)** El plano $`3x-2y+5z=0.`$

**b)** El plano $`x-y=0.`$

**c)** La recta $`x=2t,`$ $`y=-t,`$ $`z=4t.`$

**d)** Los vectores $`(a,b,c)`$ con $`b=a+c.`$

<details>
<summary><b>Ver solución</b></summary>

**a)** Despejamos $`x=\frac{2}{3}y-\frac{5}{3}z.`$ Con $`y=3,`$ $`z=0`$ sale $`(2,3,0),`$ y con $`y=0,`$ $`z=3`$ sale $`(-5,0,3).`$ **Base: {(2, 3, 0), (−5, 0, 3)}.**

**b)** Es $`x=y,`$ con $`y`$ y $`z`$ libres. **Base: {(1, 1, 0), (0, 0, 1)}.**

**c)** Todos los puntos son $`t(2,-1,4).`$ **Base: {(2, −1, 4)}.**

**d)** Son $`(a,a+c,c)=a(1,1,0)+c(0,1,1).`$ **Base: {(1, 1, 0), (0, 1, 1)}.**

</details>

---

### Ejercicio 5.31

Hallá la dimensión de cada subespacio de $`\mathbb{R}^4.`$

**a)** Los vectores $`(a,b,c,0).`$

**b)** Los vectores $`(a,b,c,d)`$ con $`d=a+b`$ y $`c=a-b.`$

**c)** Los vectores $`(a,b,c,d)`$ con $`a=b=c=d.`$

<details>
<summary><b>Ver solución</b></summary>

La dimensión es la cantidad de letras que se pueden elegir libremente.

**a)** $`a,`$ $`b`$ y $`c`$ son libres. **Dimensión 3.** Base: $`(1,0,0,0),`$ $`(0,1,0,0),`$ $`(0,0,1,0).`$

**b)** Son $`(a,b,a-b,a+b)`$ $`=a(1,0,1,1)+b(0,1,-1,1).`$ **Dimensión 2.**

**c)** Son $`a(1,1,1,1).`$ **Dimensión 1.**

</details>

---

### Ejercicio 5.32

Si $`\{v_1,v_2,v_3\}`$ es una base de $`V,`$ demostrá que también lo es $`\{u_1,u_2,u_3\},`$ con $`u_1=v_1,`$ $`u_2=v_1+v_2`$ y $`u_3=v_1+v_2+v_3.`$

<details>
<summary><b>Ver solución</b></summary>

$`V`$ tiene dimensión 3, así que alcanza con ver que los tres nuevos son independientes. Supongamos que $`c_1u_1+c_2u_2+c_3u_3=0.`$ Reemplazamos y agrupamos:

$`(c_1+c_2+c_3)v_1+(c_2+c_3)v_2`$ $`{}+c_3v_3`$ $`=0`$

Como los $`v_i`$ son independientes, los tres coeficientes son cero: $`c_3=0,`$ después $`c_2=0`$ y después $`c_1=0.`$ Entonces los tres vectores nuevos son independientes y **forman una base**.

</details>

---

### Ejercicio 5.33

Hallá, para cada matriz, una base del espacio de filas, una del espacio de columnas y el rango.

**1)** $`\begin{bmatrix}1 & -3 \\ 2 & -6\end{bmatrix}`$

**2)** $`\begin{bmatrix}1 & 2 & -1 \\ 2 & 4 & 6 \\ 0 & 0 & -8\end{bmatrix}`$

**3)** $`\begin{bmatrix}1 & 1 & 2 & 1 \\ 1 & 0 & 1 & 2 \\ 2 & 1 & 3 & 4\end{bmatrix}`$

**4)** $`\begin{bmatrix}1 & -3 & 2 & 2 & 1 \\ 0 & 3 & 6 & 0 & -2 \\ 2 & -3 & -2 & 4 & 4 \\ 3 & -3 & 6 & 6 & 3 \\ 5 & -3 & 10 & 10 & 5\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**1)** $`\begin{bmatrix}1 & -3 \\ 2 & -6\end{bmatrix}`$ → $`\begin{bmatrix}1 & -3 \\ 0 & 0\end{bmatrix}.`$

Base del espacio de filas (filas no nulas de la reducida, sin fracciones): {(1, −3)}.

Base del espacio de columnas (columnas de la matriz original donde hay pivote): {(1, 2)}. **Rango: 1.**

**2)** $`\begin{bmatrix}1 & 2 & -1 \\ 2 & 4 & 6 \\ 0 & 0 & -8\end{bmatrix}`$ → $`\begin{bmatrix}1 & 2 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0\end{bmatrix}.`$

Base del espacio de filas (filas no nulas de la reducida, sin fracciones): {(1, 2, 0), (0, 0, 1)}.

Base del espacio de columnas (columnas de la matriz original donde hay pivote): {(1, 2, 0), (−1, 6, −8)}. **Rango: 2.**

**3)** $`\begin{bmatrix}1 & 1 & 2 & 1 \\ 1 & 0 & 1 & 2 \\ 2 & 1 & 3 & 4\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 1 & 0 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}.`$

Base del espacio de filas (filas no nulas de la reducida, sin fracciones): {(1, 0, 1, 0), (0, 1, 1, 0), (0, 0, 0, 1)}.

Base del espacio de columnas (columnas de la matriz original donde hay pivote): {(1, 1, 2), (1, 0, 1), (1, 2, 4)}. **Rango: 3.**

**4)** $`\begin{bmatrix}1 & -3 & 2 & 2 & 1 \\ 0 & 3 & 6 & 0 & -2 \\ 2 & -3 & -2 & 4 & 4 \\ 3 & -3 & 6 & 6 & 3 \\ 5 & -3 & 10 & 10 & 5\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 2 & \frac{5}{3} \\ 0 & 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 & - \frac{1}{3} \\ 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0\end{bmatrix}.`$

Base del espacio de filas (filas no nulas de la reducida, sin fracciones): {(3, 0, 0, 6, 5), (0, 1, 0, 0, 0), (0, 0, 3, 0, −1)}.

Base del espacio de columnas (columnas de la matriz original donde hay pivote): {(1, 0, 2, 3, 5), (−3, 3, −3, −3, −3), (2, 6, −2, 6, 10)}. **Rango: 3.**

</details>

---

### Ejercicio 5.34

Hallá una base del subespacio generado por estos vectores.

**a)** $`(1,\ 1,\ -4,\ -3),`$ $`(2,\ 0,\ 2,\ -2),`$ $`(2,\ -1,\ 3,\ 2)`$

**b)** $`(-1,\ 1,\ -2,\ 0),`$ $`(3,\ 3,\ 6,\ 0),`$ $`(9,\ 0,\ 0,\ 3)`$

**c)** $`(1,\ 1,\ 0,\ 0),`$ $`(0,\ 0,\ 1,\ 1),`$ $`(-2,\ 0,\ 2,\ 2),`$ $`(0,\ -3,\ 0,\ 3)`$

<details>
<summary><b>Ver solución</b></summary>

**a)** Ponemos los vectores como columnas y reducimos: $`\begin{bmatrix}1 & 2 & 2 \\ 1 & 0 & -1 \\ -4 & 2 & 3 \\ -3 & -2 & 2\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0\end{bmatrix}.`$

Hay pivotes en las columnas 1, 2 y 3. **Base:** {(1, 1, −4, −3), (2, 0, 2, −2), (2, −1, 3, 2)}. **Dimensión:** 3.

**b)** Ponemos los vectores como columnas y reducimos: $`\begin{bmatrix}-1 & 3 & 9 \\ 1 & 3 & 0 \\ -2 & 6 & 0 \\ 0 & 0 & 3\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0\end{bmatrix}.`$

Hay pivotes en las columnas 1, 2 y 3. **Base:** {(−1, 1, −2, 0), (3, 3, 6, 0), (9, 0, 0, 3)}. **Dimensión:** 3.

**c)** Ponemos los vectores como columnas y reducimos: $`\begin{bmatrix}1 & 0 & -2 & 0 \\ 1 & 0 & 0 & -3 \\ 0 & 1 & 2 & 0 \\ 0 & 1 & 2 & 3\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1\end{bmatrix}.`$

Hay pivotes en las columnas 1, 2, 3 y 4. **Base:** {(1, 1, 0, 0), (0, 0, 1, 1), (−2, 0, 2, 2), (0, −3, 0, 3)}. **Dimensión:** 4.

En los tres casos los vectores dados ya eran independientes, por eso quedan todos.

</details>

---

### Ejercicio 5.35

Comprobá que el espacio de filas y el de columnas tienen la misma dimensión.

**a)** $`\begin{bmatrix}2 & 0 & 2 & 2 \\ 3 & -4 & -1 & -9 \\ 1 & 2 & 3 & 7 \\ -3 & 1 & -2 & 0\end{bmatrix}`$

**b)** $`\begin{bmatrix}2 & 3 & 5 & 7 & 4 \\ -1 & 2 & 1 & 0 & -2 \\ 4 & 1 & 5 & 9 & 8\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**a)** $`\begin{bmatrix}2 & 0 & 2 & 2 \\ 3 & -4 & -1 & -9 \\ 1 & 2 & 3 & 7 \\ -3 & 1 & -2 & 0\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 1 & 1 \\ 0 & 1 & 1 & 3 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}.`$

Base del espacio de filas (filas no nulas de la reducida, sin fracciones): {(1, 0, 1, 1), (0, 1, 1, 3)}.

Base del espacio de columnas (columnas de la matriz original donde hay pivote): {(2, 3, 1, −3), (0, −4, 2, 1)}. **Rango: 2.**

**b)** $`\begin{bmatrix}2 & 3 & 5 & 7 & 4 \\ -1 & 2 & 1 & 0 & -2 \\ 4 & 1 & 5 & 9 & 8\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 1 & 2 & 2 \\ 0 & 1 & 1 & 1 & 0 \\ 0 & 0 & 0 & 0 & 0\end{bmatrix}.`$

Base del espacio de filas (filas no nulas de la reducida, sin fracciones): {(1, 0, 1, 2, 2), (0, 1, 1, 1, 0)}.

Base del espacio de columnas (columnas de la matriz original donde hay pivote): {(2, −1, 4), (3, 2, 1)}. **Rango: 2.**

En los dos casos hay dos vectores en cada base: **las dimensiones coinciden** y son iguales al rango.

</details>

---

### Ejercicio 5.36

Elegí entre estos vectores una base del subespacio que generan y escribí los demás como combinación lineal de ella. Los llamamos v₁, v₂, … en el orden dado.

**1)** $`(1,\ -1,\ 5,\ 2),`$ $`(-2,\ 3,\ 1,\ 0),`$ $`(4,\ -5,\ 9,\ 4),`$ $`(0,\ 4,\ 2,\ -3),`$ $`(-7,\ 18,\ 2,\ -8)`$

**2)** $`(1,\ 0,\ 1,\ 1),`$ $`(-3,\ 3,\ 7,\ 1),`$ $`(-1,\ 3,\ 9,\ 3),`$ $`(-5,\ 3,\ 5,\ -1)`$

<details>
<summary><b>Ver solución</b></summary>

**1)** Ponemos los vectores como columnas y reducimos: $`\begin{bmatrix}1 & -2 & 4 & 0 & -7 \\ -1 & 3 & -5 & 4 & 18 \\ 5 & 1 & 9 & 2 & 2 \\ 2 & 0 & 4 & -3 & -8\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 2 & 0 & -1 \\ 0 & 1 & -1 & 0 & 3 \\ 0 & 0 & 0 & 1 & 2 \\ 0 & 0 & 0 & 0 & 0\end{bmatrix}.`$

Hay pivotes en las columnas 1, 2 y 4. **Base:** {(1, −1, 5, 2), (−2, 3, 1, 0), (0, 4, 2, −3)}. **Dimensión:** 3.

Los que quedaron afuera se leen en las columnas sin pivote de la reducida: **v₃ = 2v₁ − v₂** y **v₅ = −v₁ + 3v₂ + 2v₄**.

**2)** Ponemos los vectores como columnas y reducimos: $`\begin{bmatrix}1 & -3 & -1 & -5 \\ 0 & 3 & 3 & 3 \\ 1 & 7 & 9 & 5 \\ 1 & 1 & 3 & -1\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 2 & -2 \\ 0 & 1 & 1 & 1 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}.`$

Hay pivotes en las columnas 1 y 2. **Base:** {(1, 0, 1, 1), (−3, 3, 7, 1)}. **Dimensión:** 2.

Los que quedaron afuera se leen en las columnas sin pivote de la reducida: **v₃ = 2v₁ + v₂** y **v₄ = −2v₁ + v₂**.

</details>

---

### Ejercicio 5.37

Hallá una base del espacio de filas y una del espacio de columnas.

**a)** $`\begin{bmatrix}1 & -2 & -4 & 3 \\ -3 & 6 & 12 & -9 \\ 1 & 0 & 1 & 3\end{bmatrix}`$

**b)** $`\begin{bmatrix}2 & -4 & 6 & 8 \\ 2 & -1 & 3 & -5 \\ 4 & -5 & 9 & 3 \\ 0 & 1 & -1 & -2\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

**a)** $`\begin{bmatrix}1 & -2 & -4 & 3 \\ -3 & 6 & 12 & -9 \\ 1 & 0 & 1 & 3\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 1 & 3 \\ 0 & 1 & \frac{5}{2} & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}.`$

Base del espacio de filas (filas no nulas de la reducida, sin fracciones): {(1, 0, 1, 3), (0, 2, 5, 0)}.

Base del espacio de columnas (columnas de la matriz original donde hay pivote): {(1, −3, 1), (−2, 6, 0)}. **Rango: 2.**

**b)** $`\begin{bmatrix}2 & -4 & 6 & 8 \\ 2 & -1 & 3 & -5 \\ 4 & -5 & 9 & 3 \\ 0 & 1 & -1 & -2\end{bmatrix}`$ → $`\begin{bmatrix}1 & 0 & 1 & 0 \\ 0 & 1 & -1 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0\end{bmatrix}.`$

Base del espacio de filas (filas no nulas de la reducida, sin fracciones): {(1, 0, 1, 0), (0, 1, −1, 0), (0, 0, 0, 1)}.

Base del espacio de columnas (columnas de la matriz original donde hay pivote): {(2, 2, 4, 0), (−4, −1, −5, 1), (8, −5, 3, −2)}. **Rango: 3.**

Si se pidieran bases formadas por filas de la propia matriz, en a) sirven las filas 1 y 3, y en b) las filas 1, 2 y 4.

</details>

---

### Ejercicio 5.38

Decidí si $`b`$ está en el espacio de columnas de $`A.`$ Si está, escribilo como combinación lineal de las columnas.

**a)** $`A = \begin{bmatrix}1 & 3 \\ 4 & -6\end{bmatrix}`$ y $`b = \begin{bmatrix}-2 \\ 10\end{bmatrix}`$

**b)** $`A = \begin{bmatrix}1 & -4 \\ 2 & -8\end{bmatrix}`$ y $`b = \begin{bmatrix}0 \\ 1\end{bmatrix}`$

**c)** $`A = \begin{bmatrix}1 & -1 & 1 \\ 1 & 1 & -1 \\ -1 & -1 & 1\end{bmatrix}`$ y $`b = \begin{bmatrix}2 \\ 0 \\ 0\end{bmatrix}`$

<details>
<summary><b>Ver solución</b></summary>

Hay que ver si $`Ax=b`$ tiene solución: los valores de $`x`$ son los coeficientes de las columnas.

**a)** Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 3 & -2 \\ 4 & -6 & 10\end{bmatrix}`$

F₂ → F₂ − 4F₁:

$`\begin{bmatrix}1 & 3 & -2 \\ 0 & -18 & 18\end{bmatrix}`$

F₂ → F₂/(−18):

$`\begin{bmatrix}1 & 3 & -2 \\ 0 & 1 & -1\end{bmatrix}`$

F₁ → F₁ − 3F₂:

$`\begin{bmatrix}1 & 0 & 1 \\ 0 & 1 & -1\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`x_{1} = 1,\quad x_{2} = -1`$

**Verificación.** $`1 + 3 \cdot \left(-1\right) = -2;`$ $`4 \cdot 1 - 6 \cdot \left(-1\right) = 10.`$

**Sí:** $`b`$ es la primera columna menos la segunda.

**b)** Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & -4 & 0 \\ 2 & -8 & 1\end{bmatrix}`$

F₂ → F₂ − 2F₁:

$`\begin{bmatrix}1 & -4 & 0 \\ 0 & 0 & 1\end{bmatrix}`$

La fila 2 dice $`0 = 1,`$ que es imposible. **Sistema incompatible: no tiene solución.** **No está.**

**c)** Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & -1 & 1 & 2 \\ 1 & 1 & -1 & 0 \\ -1 & -1 & 1 & 0\end{bmatrix}`$

F₂ → F₂ − F₁; F₃ → F₃ + F₁:

$`\begin{bmatrix}1 & -1 & 1 & 2 \\ 0 & 2 & -2 & -2 \\ 0 & -2 & 2 & 2\end{bmatrix}`$

F₂ → F₂/2; F₃ → F₃ + 2F₂:

$`\begin{bmatrix}1 & -1 & 1 & 2 \\ 0 & 1 & -1 & -1 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁ + F₂:

$`\begin{bmatrix}1 & 0 & 0 & 1 \\ 0 & 1 & -1 & -1 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

**Sistema compatible indeterminado (SCI): tiene infinitas soluciones.**

$`x_{1} = 1;`$ $`x_{2} = x_{3} - 1,`$ con $`x_{3}`$ libre.

**Sí.** Con $`x_3=0`$ queda $`x_1=1`$ y $`x_2=-1`$: $`b`$ es la primera columna menos la segunda.

</details>

---

### Ejercicio 5.39

Demostrá:

**a)** Si $`A`$ es de $`3\times 5,`$ sus columnas son linealmente dependientes.

**b)** Si $`A`$ es de $`5\times 3,`$ sus filas son linealmente dependientes.

<details>
<summary><b>Ver solución</b></summary>

**a)** Las columnas son 5 vectores de $`\mathbb{R}^3.`$ Al ponerlas en una matriz hay 3 filas, así que hay como mucho 3 pivotes. Quedan al menos 2 columnas sin pivote, y por eso son dependientes.

**b)** Las filas de $`A`$ son las columnas de $`A^T,`$ que es de $`3\times 5.`$ Por el inciso anterior son dependientes.

</details>
