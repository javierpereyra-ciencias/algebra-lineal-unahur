# Unidad 4 · Vectores, rectas y planos

[← Volver al índice](../README.md) · [Descargar en PDF](unidad-4.pdf)

Ejercicios 4.1 a 4.26 de la guía 2026. Intentá resolver cada uno antes de abrir la solución.

> Material de un estudiante, no oficial, elaborado con asistencia de IA. Las consignas están reformuladas. Puede tener errores.

---

## Lo que hay que saber

- **Módulo (norma):** $`\|v\|=\sqrt{v\cdot v}.`$ Un vector es unitario si su módulo es 1.
- **Producto escalar:** $`u\cdot v=u_1v_1+u_2v_2+\dots`$ Da un número. Dos vectores no nulos son **ortogonales** si $`u\cdot v=0`$ y **paralelos** si uno es múltiplo del otro.
- **Producto vectorial** (en el espacio): $`u\times v`$ es un vector ortogonal a los dos.
- **Recta:** un punto $`P`$ y una dirección $`v.`$ Vectorial: $`X=P+t\,v.`$ En el plano también se escribe con una ecuación implícita $`ax+by=c,`$ donde $`(a,b)`$ es ortogonal a la recta.
- **Plano:** un punto $`P`$ y un vector normal $`n`$ (ortogonal al plano): $`n\cdot(X-P)=0,`$ que queda como $`ax+by+cz=d`$ con $`n=(a,b,c).`$

**Error típico:** en el espacio, dos rectas que no se cortan no son necesariamente paralelas. Si las direcciones no son proporcionales, son **alabeadas**.

## Problemas básicos

### Ejercicio 4.1

Dados $`u=(2,3),`$ $`v=(4,-1)`$ y $`w=(-3,2)`$: **1)** dibujalos desde el origen; **2)** calculá $`u+v`$ y comprobalo con la regla del paralelogramo; **3)** calculá $`2u-w.`$

<details>
<summary><b>Ver solución</b></summary>

**1)** y **2)** $`u+v=(2+4,\ 3-1)`$ = **(6, 2)**. En el dibujo, es la diagonal del paralelogramo de lados $`u`$ y $`v.`$

![Los tres vectores y el paralelogramo de lados u y v](img/4-1-vectores.png)

**3)** $`2u-w=(4,6)-(-3,2)`$ = **(7, 4)**.

</details>

---

### Ejercicio 4.2

Calculá el módulo de cada vector.

**1)** $`(-4,4)`$

**2)** $`(1,\sqrt{3})`$

**3)** $`(6,-8)`$

<details>
<summary><b>Ver solución</b></summary>

**1)** $`\sqrt{16+16}=\sqrt{32}=4\sqrt{2}`$

**2)** $`\sqrt{1+3}=2`$

**3)** $`\sqrt{36+64}=10`$

</details>

---

### Ejercicio 4.3

Dados $`a=(-2,5)`$ y $`b=(2,-8),`$ calculá:

**1)** $`\frac{2}{5}a`$

**2)** $`3(a+b)`$

**3)** $`\|4a-3b\|`$

<details>
<summary><b>Ver solución</b></summary>

**1)** $`\left(-\frac{4}{5},\ 2\right)`$

**2)** $`3\,(0,-3)=(0,-9)`$

**3)** $`4a-3b`$ $`=(-8,20)-(6,-24)`$ $`=(-14,44).`$ Su módulo es $`\sqrt{196+1936}=\sqrt{2132}=2\sqrt{533}\approx 46{,}2.`$

</details>

---

### Ejercicio 4.4

Mostrá que $`v=\left(\frac{3}{5},\frac{4}{5}\right)`$ es unitario.

<details>
<summary><b>Ver solución</b></summary>

$`\|v\|=\sqrt{\frac{9}{25}+\frac{16}{25}}=\sqrt{\frac{25}{25}}=1.`$ **Es unitario.**

</details>

---

### Ejercicio 4.5

Decidí si los vectores de cada par son ortogonales, paralelos o ninguna de las dos cosas, y dibujalos.

**1)** $`u=(3,5)`$ y $`v=(-6,-10)`$

**2)** $`u=(-2,9)`$ y $`v=(6,10)`$

**3)** $`u=(7,0)`$ y $`v=(0,-23)`$

<details>
<summary><b>Ver solución</b></summary>

**1)** $`v=-2u`$: son **paralelos**, con sentidos opuestos.

**2)** $`u\cdot v=-12+90=78\neq 0,`$ así que no son ortogonales. Tampoco son proporcionales: $`\frac{6}{-2}\neq\frac{10}{9}.`$ **Ninguna de las dos cosas.**

**3)** $`u\cdot v=0`$: son **ortogonales**.

![Los tres pares de vectores](img/4-5-pares.png)

</details>

---

### Ejercicio 4.6

Decidí si el punto $`P`$ pertenece a la recta.

**1)** $`X=(3,5)+t(1,-2)`$ y $`P=(1,1)`$

**2)** $`X=(3,-2)+t(1,1)`$ y $`P=\left(\frac{5}{2},-\frac{5}{2}\right)`$

**3)** $`2x+y=3`$ y $`P=(0,3)`$

**4)** $`4x-3y=-2`$ y $`P=(1,-2)`$

**5)** $`x=4+5t,`$ $`y=3-2t`$ y $`P=(-6,7)`$

**6)** $`x=-8+2t,`$ $`y=11-3t`$ y $`P=(-1,2)`$

<details>
<summary><b>Ver solución</b></summary>

Con parámetro: buscamos el $`t`$ que da la primera coordenada y vemos si también da la segunda. Con ecuación implícita: reemplazamos.

**1)** $`3+t=1`$ da $`t=-2.`$ Entonces $`y=5+4=9,`$ que no es 1. **No pertenece.**

**2)** $`3+t=\frac{5}{2}`$ da $`t=-\frac{1}{2}.`$ Entonces $`y=-2-\frac{1}{2}=-\frac{5}{2}.`$ **Pertenece.**

**3)** $`2\cdot 0+3=3.`$ **Pertenece.**

**4)** $`4\cdot 1-3\cdot(-2)=10\neq -2.`$ **No pertenece.**

**5)** $`4+5t=-6`$ da $`t=-2.`$ Entonces $`y=3+4=7.`$ **Pertenece.**

**6)** $`-8+2t=-1`$ da $`t=\frac{7}{2}.`$ Entonces $`y=11-\frac{21}{2}=\frac{1}{2},`$ que no es 2. **No pertenece.**

</details>

---

### Ejercicio 4.7

Escribí las ecuaciones vectorial, paramétricas e implícita de cada recta del plano.

**1)** Pasa por el origen con dirección $`(2,-1).`$

**2)** Pasa por $`(0,-2)`$ y es paralela a $`(2,1).`$

**3)** Pasa por $`(1,-2)`$ con dirección $`(2,1).`$

**4)** Pasa por $`P=(1,-1)`$ y $`Q=(3,2).`$

**5)** Pasa por $`P=(2,-3)`$ y $`Q=(3,-3).`$

**6)** Pasa por $`A=(2,-3)`$ y $`B=(0,1).`$

**7)** Todos sus puntos tienen abscisa 5.

**8)** Tiene ecuación implícita $`5x-7y=1.`$

**9)** Es paralela a $`y=3`$ y pasa por $`(2,-1).`$

**10)** Es paralela a $`-x+3y=2`$ y pasa por $`(2,-1).`$

**11)** Tiene la dirección del vector que va de $`A=(1,-2)`$ a $`B=(1,-1)`$ y pasa por $`(3,1).`$

**12)** Pasa por el origen y es ortogonal a $`(-2,3).`$

**13)** Pasa por $`(-2,3)`$ y es ortogonal a $`(1,-4).`$

<details>
<summary><b>Ver solución</b></summary>

La implícita sale de tomar una normal ortogonal a la dirección: si la dirección es $`(p,q),`$ sirve $`(q,-p).`$

**1)** Vectorial: $`(x,y) = (0,\ 0) + t\,(2,\ -1).`$ Paramétricas: $`x = 2 t,`$ $`y = - t.`$ Implícita: $`x + 2 y = 0.`$

**2)** Vectorial: $`(x,y) = (0,\ -2) + t\,(2,\ 1).`$ Paramétricas: $`x = 2 t,`$ $`y = t - 2.`$ Implícita: $`x - 2 y = 4.`$

**3)** Vectorial: $`(x,y) = (1,\ -2) + t\,(2,\ 1).`$ Paramétricas: $`x = 2 t + 1,`$ $`y = t - 2.`$ Implícita: $`x - 2 y = 5.`$

**4)** La dirección es $`Q-P=(2,3).`$ Vectorial: $`(x,y) = (1,\ -1) + t\,(2,\ 3).`$ Paramétricas: $`x = 2 t + 1,`$ $`y = 3 t - 1.`$ Implícita: $`3 x - 2 y = 5.`$

**5)** La dirección es $`Q-P=(1,0)`$: es horizontal. Vectorial: $`(x,y) = (2,\ -3) + t\,(1,\ 0).`$ Paramétricas: $`x = t + 2,`$ $`y = -3.`$ Implícita: $`y = -3.`$

**6)** La dirección es $`B-A=(-2,4);`$ usamos la mitad, $`(-1,2).`$ Vectorial: $`(x,y) = (2,\ -3) + t\,(-1,\ 2).`$ Paramétricas: $`x = 2 - t,`$ $`y = 2 t - 3.`$ Implícita: $`2 x + y = 1.`$

**7)** Es vertical, con dirección $`(0,1).`$ Vectorial: $`(x,y) = (5,\ 0) + t\,(0,\ 1).`$ Paramétricas: $`x = 5,`$ $`y = t.`$ Implícita: $`x = 5.`$

**8)** La normal es $`(5,-7),`$ entonces una dirección es $`(7,5).`$ Un punto es $`(3,2),`$ porque $`15-14=1.`$ Vectorial: $`(x,y) = (3,\ 2) + t\,(7,\ 5).`$ Paramétricas: $`x = 7 t + 3,`$ $`y = 5 t + 2.`$ Implícita: $`5 x - 7 y = 1.`$

**9)** La recta $`y=3`$ es horizontal, con dirección $`(1,0).`$ Vectorial: $`(x,y) = (2,\ -1) + t\,(1,\ 0).`$ Paramétricas: $`x = t + 2,`$ $`y = -1.`$ Implícita: $`y = -1.`$

**10)** La normal es $`(-1,3),`$ entonces una dirección es $`(3,1).`$ Vectorial: $`(x,y) = (2,\ -1) + t\,(3,\ 1).`$ Paramétricas: $`x = 3 t + 2,`$ $`y = t - 1.`$ Implícita: $`x - 3 y = 5.`$

**11)** La dirección es $`B-A=(0,1)`$: es vertical. Vectorial: $`(x,y) = (3,\ 1) + t\,(0,\ 1).`$ Paramétricas: $`x = 3,`$ $`y = t + 1.`$ Implícita: $`x = 3.`$

**12)** Una dirección ortogonal a $`(-2,3)`$ es $`(3,2).`$ Vectorial: $`(x,y) = (0,\ 0) + t\,(3,\ 2).`$ Paramétricas: $`x = 3 t,`$ $`y = 2 t.`$ Implícita: $`2 x - 3 y = 0.`$

**13)** Una dirección ortogonal a $`(1,-4)`$ es $`(4,1).`$ Vectorial: $`(x,y) = (-2,\ 3) + t\,(4,\ 1).`$ Paramétricas: $`x = 4 t - 2,`$ $`y = t + 3.`$ Implícita: $`x - 4 y = -14.`$

</details>

---

### Ejercicio 4.8

Hallá en cada caso un vector ortogonal a los dos.

**1)** $`u=(-7,\ 3,\ 1)`$ y $`v=(2,\ 0,\ 4)`$

**2)** $`u=(-1,\ -1,\ -1)`$ y $`v=(2,\ 0,\ 2)`$

<details>
<summary><b>Ver solución</b></summary>

El producto vectorial $`u\times v`$ $`=(u_2v_3-u_3v_2,\ u_3v_1-u_1v_3,\ u_1v_2-u_2v_1)`$ siempre sirve.

**1)** $`u\times v=(12,\ 30,\ -6).`$ Control: $`u\cdot(12,30,-6)=-84+90-6=0`$ y $`v\cdot(12,30,-6)=24-24=0.`$

**2)** $`u\times v=(-2,\ 0,\ 2).`$ Control: $`u\cdot(-2,0,2)=2-2=0`$ y $`v\cdot(-2,0,2)=-4+4=0.`$

</details>

---

### Ejercicio 4.9

**1)** Escribí una ecuación vectorial de la recta que cumple:

**a)** tiene dirección $`(2,-1,3)`$ y pasa por $`(1,2,-1);`$ **b)** es paralela a $`X=(1,5,7)+t(2,3,-4)`$ y pasa por el origen; **c)** pasa por $`(1,5,1)`$ y $`(-4,2,3).`$

**2)** ¿Pertenecen $`P=(1,1,1)`$ y $`Q=(5,0,5)`$ a la recta del inciso 1a?

**3)** Mostrá dos puntos de la recta del inciso 1b.

<details>
<summary><b>Ver solución</b></summary>

**1a)** Vectorial: $`(x,y,z) = (1,\ 2,\ -1) + t\,(2,\ -1,\ 3).`$ Paramétricas: $`x = 2 t + 1,`$ $`y = 2 - t,`$ $`z = 3 t - 1.`$

**1b)** Usamos la misma dirección. Vectorial: $`(x,y,z) = (0,\ 0,\ 0) + t\,(2,\ 3,\ -4).`$ Paramétricas: $`x = 2 t,`$ $`y = 3 t,`$ $`z = - 4 t.`$

**1c)** La dirección es la resta de los puntos, $`(-5,-3,2).`$ Vectorial: $`(x,y,z) = (1,\ 5,\ 1) + t\,(-5,\ -3,\ 2).`$ Paramétricas: $`x = 1 - 5 t,`$ $`y = 5 - 3 t,`$ $`z = 2 t + 1.`$

**2)** Para $`P`$: $`1+2t=1`$ da $`t=0,`$ pero entonces $`y=2`$ y no 1. **P no pertenece.** Para $`Q`$: $`1+2t=5`$ da $`t=2,`$ y con ese valor $`y=0`$ y $`z=5.`$ **Q pertenece.**

**3)** Con $`t=0`$ sale **(0, 0, 0)** y con $`t=1`$ sale **(2, 3, −4)**.

</details>

---

### Ejercicio 4.10

**1)** Escribí una ecuación del plano que cumple:

**a)** pasa por $`(1,2,-1)`$ y es perpendicular a $`(-1,2,3);`$ **b)** es paralelo a $`x+y+1=0`$ y pasa por $`(1,1,-1);`$ **c)** pasa por $`(2,-1,0)`$ y es perpendicular a la recta $`X=t(1,0,-1).`$

**2)** Escribí también una ecuación vectorial de cada uno.

**3)** Mostrá dos puntos del plano 1a.

**4)** ¿Pertenecen el origen y $`(1,1,1)`$ al plano 1a?

<details>
<summary><b>Ver solución</b></summary>

**1)** y **2)** Con la normal y el punto sale la ecuación. Para la vectorial usamos dos vectores ortogonales a la normal que no sean paralelos.

**a)** Ecuación: $`x - 2 y - 3 z = 0.`$ Vectorial: $`(x,y,z)`$ $`= (1,\ 2,\ -1) + s\,(2,\ 1,\ 0) + t\,(3,\ 0,\ 1).`$

**b)** Los planos paralelos comparten la normal, $`(1,1,0).`$ Ecuación: $`x + y = 2.`$ Vectorial: $`(x,y,z)`$ $`= (1,\ 1,\ -1) + s\,(1,\ -1,\ 0) + t\,(0,\ 0,\ 1).`$

**c)** La dirección de la recta, $`(1,0,-1),`$ es la normal del plano. Ecuación: $`x - z = 2.`$ Vectorial: $`(x,y,z)`$ $`= (2,\ -1,\ 0) + s\,(0,\ 1,\ 0) + t\,(1,\ 0,\ 1).`$

**3)** Por ejemplo, **(1, 2, −1)** y **(2, 1, 0)**.

**4)** El origen cumple la ecuación: **pertenece**. Con $`(1,1,1)`$ queda $`1-2-3=-4\neq 0`$: **no pertenece**.

</details>

---

### Ejercicio 4.11

Hallá una ecuación del plano que pasa por los tres puntos.

**1)** $`P=(-2,\ 1,\ 1),`$ $`Q=(0,\ 2,\ 3)`$ y $`R=(1,\ 0,\ -1)`$

**2)** $`P=(3,\ 2,\ 1),`$ $`Q=(2,\ 1,\ -1)`$ y $`R=(-1,\ 3,\ 2)`$

<details>
<summary><b>Ver solución</b></summary>

Con los tres puntos armamos dos vectores del plano. Su producto vectorial es una normal.

**1)** $`Q-P=(2,\ 1,\ 2)`$ y $`R-P=(3,\ -1,\ -2).`$ La normal es $`(2,\ 1,\ 2) \times (3,\ -1,\ -2) = (0,\ 10,\ -5).`$ Ecuación: $`2 y - z = 1.`$ Vectorial: $`(x,y,z)`$ $`= (-2,\ 1,\ 1) + s\,(1,\ 0,\ 0) + t\,(0,\ 1,\ 2).`$

**2)** $`Q-P=(-1,\ -1,\ -2)`$ y $`R-P=(-4,\ 1,\ 1).`$ La normal es $`(-1,\ -1,\ -2) \times (-4,\ 1,\ 1) = (1,\ 9,\ -5).`$ Ecuación: $`x + 9 y - 5 z = 16.`$ Vectorial: $`(x,y,z)`$ $`= (3,\ 2,\ 1) + s\,(9,\ -1,\ 0) + t\,(5,\ 0,\ 1).`$

</details>

---

### Ejercicio 4.12

Hallá las ecuaciones vectorial y paramétricas de la recta donde se cortan los planos.

**1)** $`-2x+3y+7z+2=0`$ y $`x+2y-3z+5=0`$

**2)** $`3x-5y+2z=0`$ y $`z=0`$

<details>
<summary><b>Ver solución</b></summary>

**1)** Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}-2 & 3 & 7 & -2 \\ 1 & 2 & -3 & -5\end{bmatrix}`$

F₁ ↔ F₂; F₂ → F₂ + 2F₁:

$`\begin{bmatrix}1 & 2 & -3 & -5 \\ 0 & 7 & 1 & -12\end{bmatrix}`$

F₁ → 7F₁ − 2F₂:

$`\begin{bmatrix}7 & 0 & -23 & -11 \\ 0 & 7 & 1 & -12\end{bmatrix}`$

F₁ → F₁/7; F₂ → F₂/7:

$`\begin{bmatrix}1 & 0 & - \frac{23}{7} & - \frac{11}{7} \\ 0 & 1 & \frac{1}{7} & - \frac{12}{7}\end{bmatrix}`$

**Sistema compatible indeterminado (SCI): tiene infinitas soluciones.**

$`x = \frac{23 z}{7} - \frac{11}{7};`$ $`y = - \frac{z}{7} - \frac{12}{7},`$ con $`z`$ libre.

Esa es la recta. Para que la dirección quede sin fracciones tomamos $`z=7t.`$ Vectorial: $`(x,y,z)`$ $`= (- \frac{11}{7},\ - \frac{12}{7},\ 0) + t\,(23,\ -1,\ 7).`$ Paramétricas: $`x = 23 t - \frac{11}{7},`$ $`y = - t - \frac{12}{7},`$ $`z = 7 t.`$

**2)** Con $`z=0`$ queda $`3x=5y.`$ Una solución es $`x=5,`$ $`y=3.`$ Vectorial: $`(x,y,z) = (0,\ 0,\ 0) + t\,(5,\ 3,\ 0).`$ Paramétricas: $`x = 5 t,`$ $`y = 3 t,`$ $`z = 0.`$

</details>

---

## Problemas avanzados

### Ejercicio 4.13

$`a`$ y $`b`$ son vectores; $`\alpha`$ y $`\beta`$ son números. ¿Cada expresión es un vector o un escalar (un número)?

**1)** $`-a`$

**2)** $`\|a\|`$

**3)** $`a+b`$

**4)** $`a\cdot b`$

**5)** $`\alpha(a\cdot b)`$

**6)** $`\alpha a`$

**7)** $`\alpha\beta`$

**8)** $`\|a+b\|`$

**9)** $`a\cdot(a+b)`$

**10)** $`\frac{1}{\beta}a,`$ con $`\beta\neq 0`$

<details>
<summary><b>Ver solución</b></summary>

**Vectores: 1, 3, 6 y 10.** Sumar vectores o multiplicarlos por un número da otro vector.

**Escalares: 2, 4, 5, 7, 8 y 9.** El módulo y el producto escalar dan números, y las operaciones entre números también.

</details>

---

### Ejercicio 4.14

Dados $`u=(5,-4),`$ $`v=(4,1)`$ y $`w=(1,2),`$ hallá los números $`\lambda`$ y $`\beta`$ para que $`u=\lambda v+\beta w.`$

<details>
<summary><b>Ver solución</b></summary>

Igualando coordenadas queda el sistema $`4\lambda+\beta=5;`$ $`\lambda+2\beta=-4.`$ Llamamos $`c_1=\lambda`$ y $`c_2=\beta.`$ Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}4 & 1 & 5 \\ 1 & 2 & -4\end{bmatrix}`$

F₁ ↔ F₂; F₂ → F₂ − 4F₁:

$`\begin{bmatrix}1 & 2 & -4 \\ 0 & -7 & 21\end{bmatrix}`$

F₂ → F₂/(−7):

$`\begin{bmatrix}1 & 2 & -4 \\ 0 & 1 & -3\end{bmatrix}`$

F₁ → F₁ − 2F₂:

$`\begin{bmatrix}1 & 0 & 2 \\ 0 & 1 & -3\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`c_{1} = 2,\quad c_{2} = -3`$

**Verificación.** $`4 \cdot 2 + \left(-3\right) = 5;`$ $`2 + 2 \cdot \left(-3\right) = -4.`$

Entonces **λ = 2 y β = −3**.

</details>

---

### Ejercicio 4.15

Hallá $`x`$ si $`3a-5b+2x=0,`$ con $`a=(-3,1)`$ y $`b=(-2,5).`$

<details>
<summary><b>Ver solución</b></summary>

Despejamos: $`x`$ $`=\frac{1}{2}(5b-3a)`$ $`=\frac{1}{2}\left((-10,25)-(-9,3)\right)`$ $`=\frac{1}{2}(-1,22).`$ **x = (−1/2, 11).**

</details>

---

### Ejercicio 4.16

Hallá los valores de $`t`$ para que $`(t,\ t+1)`$ tenga módulo $`\sqrt{5}.`$

<details>
<summary><b>Ver solución</b></summary>

Elevamos al cuadrado: $`t^2+(t+1)^2=5,`$ o sea $`2t^2+2t-4=0.`$ Dividimos por 2 y factorizamos: $`(t+2)(t-1)=0.`$ **t = −2 o t = 1.**

Los vectores son $`(-2,-1)`$ y $`(1,2),`$ los dos de módulo $`\sqrt{5}.`$

</details>

---

### Ejercicio 4.17

Hallá el vector de módulo 4 que tiene la misma dirección y el mismo sentido que $`a=(-6,8).`$

<details>
<summary><b>Ver solución</b></summary>

Dividimos $`a`$ por su módulo para hacerlo unitario y multiplicamos por 4. Como $`\|a\|=\sqrt{36+64}=10`$:

$`\frac{4}{10}(-6,8)`$ = **(−12/5, 16/5)**

</details>

---

### Ejercicio 4.18

Dados $`u=(-3,6)`$ y $`v=(2,\alpha),`$ hallá $`\alpha`$ para que sean: **1)** ortogonales; **2)** paralelos.

<details>
<summary><b>Ver solución</b></summary>

**1)** $`u\cdot v=-6+6\alpha=0.`$ **α = 1.**

**2)** Tiene que ser $`v=c\,u.`$ De la primera coordenada, $`-3c=2`$ da $`c=-\frac{2}{3}.`$ Entonces $`\alpha=6\cdot\left(-\frac{2}{3}\right).`$ **α = −4.**

</details>

---

### Ejercicio 4.19

Dados $`u=(1,\alpha)`$ y $`v=(2,\beta),`$ hallá $`\alpha`$ y $`\beta`$ para que sean: **1)** ortogonales; **2)** paralelos.

<details>
<summary><b>Ver solución</b></summary>

**1)** $`u\cdot v=2+\alpha\beta=0.`$ Sirven todos los pares con **αβ = −2**, por ejemplo $`\alpha=1`$ y $`\beta=-2.`$

**2)** La primera coordenada obliga a que $`v=2u.`$ Sirven todos los pares con **β = 2α**, con $`\alpha`$ cualquiera.

</details>

---

### Ejercicio 4.20

Hallá la intersección de L₁ y L₂.

**1)** L₁: $`2x-3y=1;`$ L₂: $`X=(1,2)+t(1,-1)`$

**2)** L₁ pasa por $`A=(0,2)`$ y $`B=(4,4);`$ L₂ pasa por $`(1,6)`$ y su dirección es ortogonal a $`(3,1)`$

**3)** L₁ tiene todos los puntos de ordenada 4; L₂ pasa por $`(1,2)`$ y es paralela a $`(1,1)`$

<details>
<summary><b>Ver solución</b></summary>

Escribimos las dos en forma vectorial, con parámetro $`t`$ en L₁ y $`u`$ en L₂, e igualamos.

**1)** L₁ pasa por $`(2,1)`$ con dirección $`(3,2),`$ porque su normal es $`(2,-3).`$ Igualando coordenadas queda $`t = 0`$ en L₁ y $`u = 1`$ en L₂. **Se cortan en el punto (2, 1).**

**2)** L₁ tiene dirección $`B-A=(4,2).`$ La dirección de L₂ es ortogonal a $`(3,1),`$ por ejemplo $`(1,-3).`$ Igualando coordenadas queda $`t = \frac{1}{2}`$ en L₁ y $`u = 1`$ en L₂. **Se cortan en el punto (2, 3).**

**3)** L₁ es horizontal: pasa por $`(0,4)`$ con dirección $`(1,0).`$ Igualando coordenadas queda $`t = 3`$ en L₁ y $`u = 2`$ en L₂. **Se cortan en el punto (3, 4).**

Los dibujos están en el ejercicio 4.21.

</details>

---

### Ejercicio 4.21

Hallá la intersección de L₁ y L₂ y decí qué significa geométricamente.

**1)** L₁: $`2x-3y=1;`$ L₂: $`X=(1,2)+t(1,-1)`$

**2)** L₁ pasa por $`A=(0,2)`$ y $`B=(4,4);`$ L₂ pasa por $`(1,6)`$ y su dirección es ortogonal a $`(3,1)`$

**3)** L₁ tiene todos los puntos de ordenada 4; L₂ pasa por $`(1,2)`$ y es paralela a $`(1,1)`$

**4)** L₁: $`x-2y=4;`$ L₂: $`X=(4,0)+k(2,1)`$

**5)** L₁: $`3x+y=5;`$ L₂ pasa por $`(1,1)`$ y es paralela a $`(-1,3)`$

<details>
<summary><b>Ver solución</b></summary>

Los tres primeros incisos son los del 4.20: rectas que se cortan en un punto.

**1)** L₁ pasa por $`(2,1)`$ con dirección $`(3,2),`$ porque su normal es $`(2,-3).`$ Igualando coordenadas queda $`t = 0`$ en L₁ y $`u = 1`$ en L₂. **Se cortan en el punto (2, 1).**

**2)** L₁ tiene dirección $`B-A=(4,2).`$ La dirección de L₂ es ortogonal a $`(3,1),`$ por ejemplo $`(1,-3).`$ Igualando coordenadas queda $`t = \frac{1}{2}`$ en L₁ y $`u = 1`$ en L₂. **Se cortan en el punto (2, 3).**

**3)** L₁ es horizontal: pasa por $`(0,4)`$ con dirección $`(1,0).`$ Igualando coordenadas queda $`t = 3`$ en L₁ y $`u = 2`$ en L₂. **Se cortan en el punto (3, 4).**

**4)** L₁ pasa por $`(4,0)`$ con dirección $`(2,1),`$ porque su normal es $`(1,-2).`$ Las direcciones son proporcionales y comparten un punto: son **la misma recta**.

**5)** L₁ pasa por $`(0,5)`$ con dirección $`(1,-3),`$ porque su normal es $`(3,1).`$ Las direcciones son proporcionales y no comparten puntos: son **paralelas distintas**, sin intersección.

![Las cinco situaciones del ejercicio: tres pares que se cortan, uno que coincide y uno paralelo](img/4-21-rectas.png)

</details>

---

### Ejercicio 4.22

Mostrá que no existen $`c_1,`$ $`c_2`$ y $`c_3`$ tales que $`c_1(1,2,-3)+c_2(5,7,1)`$ $`{}+c_3(6,9,-2)`$ $`=(4,5,0).`$

<details>
<summary><b>Ver solución</b></summary>

Cada coordenada da una ecuación. Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 5 & 6 & 4 \\ 2 & 7 & 9 & 5 \\ -3 & 1 & -2 & 0\end{bmatrix}`$

F₂ → F₂ − 2F₁; F₃ → F₃ + 3F₁:

$`\begin{bmatrix}1 & 5 & 6 & 4 \\ 0 & -3 & -3 & -3 \\ 0 & 16 & 16 & 12\end{bmatrix}`$

F₂ → F₂/(−3); F₃ → F₃ − 16F₂:

$`\begin{bmatrix}1 & 5 & 6 & 4 \\ 0 & 1 & 1 & 1 \\ 0 & 0 & 0 & -4\end{bmatrix}`$

La fila 3 dice $`0 = -4,`$ que es imposible. **Sistema incompatible: no tiene solución.** Por eso esos números no existen.

</details>

---

### Ejercicio 4.23

Hallá todos los $`c_1,`$ $`c_2`$ y $`c_3`$ tales que $`c_1(2,7,8)+c_2(1,-1,3)`$ $`{}+c_3(3,6,11)`$ $`=(0,0,0).`$

<details>
<summary><b>Ver solución</b></summary>

Cada coordenada da una ecuación. Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}2 & 1 & 3 & 0 \\ 7 & -1 & 6 & 0 \\ 8 & 3 & 11 & 0\end{bmatrix}`$

F₂ → 2F₂ − 7F₁; F₃ → F₃ − 4F₁:

$`\begin{bmatrix}2 & 1 & 3 & 0 \\ 0 & -9 & -9 & 0 \\ 0 & -1 & -1 & 0\end{bmatrix}`$

F₂ ↔ F₃; F₂ → −F₂; F₃ → F₃ + 9F₂:

$`\begin{bmatrix}2 & 1 & 3 & 0 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁ − F₂:

$`\begin{bmatrix}2 & 0 & 2 & 0 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁/2:

$`\begin{bmatrix}1 & 0 & 1 & 0 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

**Sistema compatible indeterminado (SCI): tiene infinitas soluciones.**

$`c_{1} = - c_{3};`$ $`c_{2} = - c_{3},`$ con $`c_{3}`$ libre.

Por ejemplo, con $`c_3=-1`$ quedan $`c_1=c_2=1`$: el tercer vector es la suma de los otros dos.

</details>

---

### Ejercicio 4.24

Demostrá:

**1)** $`\|u+v\|^2+\|u-v\|^2`$ $`=2\|u\|^2+2\|v\|^2`$

**2)** $`u\cdot v=\frac{1}{4}\|u+v\|^2-\frac{1}{4}\|u-v\|^2`$

**3)** $`\|u\times v\|^2=\|u\|^2\|v\|^2-(u\cdot v)^2,`$ en el espacio

<details>
<summary><b>Ver solución</b></summary>

Para 1 y 2 usamos que $`\|w\|^2=w\cdot w`$ y desarrollamos:

$`\|u+v\|^2=\|u\|^2+2\,u\cdot v+\|v\|^2`$

$`\|u-v\|^2=\|u\|^2-2\,u\cdot v+\|v\|^2`$

**1)** Sumamos las dos: los términos $`2\,u\cdot v`$ se cancelan y queda $`2\|u\|^2+2\|v\|^2.`$

**2)** Las restamos: queda $`4\,u\cdot v.`$ Dividiendo por 4 sale la igualdad.

**3)** Escribimos los dos lados con coordenadas. A la izquierda:

$`(u_2v_3-u_3v_2)^2+(u_3v_1-u_1v_3)^2`$ $`{}+(u_1v_2-u_2v_1)^2`$

Al desarrollar aparecen los seis cuadrados $`u_i^2v_j^2`$ con $`i\neq j,`$ menos $`2u_iv_iu_jv_j`$ para cada par $`i<j.`$

A la derecha, $`(u_1^2+u_2^2+u_3^2)(v_1^2+v_2^2+v_3^2)`$ da los nueve cuadrados $`u_i^2v_j^2.`$ Al restar $`(u_1v_1+u_2v_2+u_3v_3)^2`$ se van los tres con $`i=j`$ y quedan restando los mismos dobles productos. **Los dos lados son iguales.**

</details>

---

### Ejercicio 4.25

**1)** Demostrá que $`u\cdot(v\times w)`$ es el determinante de la matriz que tiene a $`u,`$ $`v`$ y $`w`$ como filas.

**2)** Usalo para calcularlo con $`u=(-1,4,7),`$ $`v=(6,-7,3)`$ y $`w=(4,0,1).`$

<details>
<summary><b>Ver solución</b></summary>

**1)** Desarrollamos el determinante por la primera fila:

$`u_1(v_2w_3-v_3w_2)-u_2(v_1w_3-v_3w_1)`$ $`{}+u_3(v_1w_2-v_2w_1)`$

Los paréntesis, con su signo, son las tres coordenadas de $`v\times w.`$ Entonces esa suma es $`u\cdot(v\times w).`$

**2)** Desarrollamos por la primera fila, con signos alternados +, −, +. Los menores son:

$`M_{11} = \begin{vmatrix}-7 & 3 \\ 0 & 1\end{vmatrix} = -7`$

$`M_{12} = \begin{vmatrix}6 & 3 \\ 4 & 1\end{vmatrix} = -6`$

$`M_{13} = \begin{vmatrix}6 & -7 \\ 4 & 0\end{vmatrix} = 28`$

Entonces el determinante es $`-(-7) - 4 \cdot (-6) + 7 \cdot 28 = 227.`$

</details>

---

### Ejercicio 4.26

Hallá las intersecciones e interpretalas geométricamente.

**A. Dos rectas en el plano**

**1)** L₁: $`2x-3y=1;`$ L₂: $`y=-4x+9`$

**2)** L₁: $`3x-6y=15;`$ L₂: $`x=2+2t,`$ $`y=-1+t`$

**3)** L₁: $`y=2x-3;`$ L₂: $`-4x+2y+6=0`$

**B. Dos rectas en el espacio**

**1)** L₁: $`X=(2,\ 1,\ 3)+t(1,\ 2,\ -1);`$ L₂: $`X=(2,\ 1,\ 3)+u(-1,\ 3,\ 1)`$

**2)** L₁: $`X=(1,\ -3,\ 0)+t(2,\ -1,\ 4);`$ L₂: $`X=(2,\ 5,\ -1)+u(-4,\ 2,\ -8)`$

**3)** L₁: $`X=(3,\ 0,\ 1)+t(-1,\ 2,\ 4);`$ L₂: $`X=(2,\ 2,\ 5)+u(1,\ -2,\ -4)`$

**4)** L₁: $`X=(1,\ 0,\ 2)+t(1,\ -1,\ 3);`$ L₂: $`X=(0,\ 2,\ 1)+u(2,\ 1,\ 0)`$

**C. Dos planos**

**1)** π₁ pasa por $`(1,-1,2)`$ con normal $`(2,3,-1);`$ π₂: $`x-2y+4z-5=0`$

**2)** π₁ pasa por $`(1,0,3),`$ $`(2,-1,1)`$ y $`(0,2,4);`$ π₂: $`4x+6y-2z=12`$

**3)** π₁: $`2x-y+3z-4=0;`$ π₂: $`X=(2,0,0)+u(1,2,0)+v(0,3,1)`$

**D. Una recta y un plano**

**1)** $`X=(1,\ -1,\ 0)+t(1,\ 2,\ 3);`$ plano $`2 x - y + z = 5`$

**2)** $`X=(2,\ 1,\ 0)+t(3,\ -1,\ 2);`$ plano $`x + 5 y + z = 4`$

**3)** $`X=(2,\ 0,\ -1)+t(2,\ 1,\ -3);`$ plano $`x - 5 y - z = 3`$

**E. Tres planos**

**1)** $`x-2y+z=3;`$ $`2x-4y+2z=6;`$ $`-x+2y-z=-3`$

**2)** $`2x+y-3z=4;`$ $`4x+2y-6z=12;`$ $`-2x-y+3z=5`$

**3)** $`x+3y-z=2;`$ $`2x+6y-2z=4;`$ $`3x-y+2z=5`$

**4)** $`x-y+z=2;`$ $`2x+y-z=1;`$ $`x+2y+2z=9`$

**5)** $`x+y+z=1;`$ $`2x+2y+2z=4;`$ $`-3x-3y-3z=9`$

<details>
<summary><b>Ver solución</b></summary>

#### A. Dos rectas en el plano

**1)** L₁ pasa por $`(2,1)`$ con dirección $`(3,2);`$ L₂ pasa por $`(0,9)`$ con dirección $`(1,-4).`$ Igualando coordenadas queda $`t = 0`$ en L₁ y $`u = 2`$ en L₂. **Se cortan en el punto (2, 1).**

**2)** L₁ pasa por $`(5,0)`$ con dirección $`(2,1);`$ L₂ pasa por $`(2,-1)`$ con dirección $`(2,1).`$ Las direcciones son proporcionales y no comparten puntos: son **paralelas distintas**, sin intersección.

**3)** Las dos se pueden escribir como $`2x-y=3.`$ Las direcciones son proporcionales y comparten un punto: son **la misma recta**.

#### B. Dos rectas en el espacio

**1)** Igualando coordenadas queda $`t = 0`$ en L₁ y $`u = 0`$ en L₂. **Se cortan en el punto (2, 1, 3).**

**2)** Las direcciones son proporcionales y no comparten puntos: son **paralelas distintas**, sin intersección.

**3)** Las direcciones son proporcionales y comparten un punto: son **la misma recta**.

**4)** Las direcciones no son proporcionales, pero al igualar las tres coordenadas no hay solución: son **alabeadas** (no se cortan ni son paralelas).

#### C. Dos planos

**1)** La ecuación de π₁ es $`2x+3y-z=-3.`$ Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}2 & 3 & -1 & -3 \\ 1 & -2 & 4 & 5\end{bmatrix}`$

F₁ ↔ F₂; F₂ → F₂ − 2F₁:

$`\begin{bmatrix}1 & -2 & 4 & 5 \\ 0 & 7 & -9 & -13\end{bmatrix}`$

F₁ → 7F₁ + 2F₂:

$`\begin{bmatrix}7 & 0 & 10 & 9 \\ 0 & 7 & -9 & -13\end{bmatrix}`$

F₁ → F₁/7; F₂ → F₂/7:

$`\begin{bmatrix}1 & 0 & \frac{10}{7} & \frac{9}{7} \\ 0 & 1 & - \frac{9}{7} & - \frac{13}{7}\end{bmatrix}`$

**Sistema compatible indeterminado (SCI): tiene infinitas soluciones.**

$`x = \frac{9}{7} - \frac{10 z}{7};`$ $`y = \frac{9 z}{7} - \frac{13}{7},`$ con $`z`$ libre.

Hay una sola variable libre: **los planos se cortan en una recta**.

**2)** Con dos vectores de π₁, $`(1,-1,-2)\times(-1,2,1)=(3,1,1),`$ y la ecuación es $`3x+y+z=6.`$ Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}3 & 1 & 1 & 6 \\ 4 & 6 & -2 & 12\end{bmatrix}`$

F₂ → 3F₂ − 4F₁:

$`\begin{bmatrix}3 & 1 & 1 & 6 \\ 0 & 14 & -10 & 12\end{bmatrix}`$

F₂ → F₂/2:

$`\begin{bmatrix}3 & 1 & 1 & 6 \\ 0 & 7 & -5 & 6\end{bmatrix}`$

F₁ → 7F₁ − F₂:

$`\begin{bmatrix}21 & 0 & 12 & 36 \\ 0 & 7 & -5 & 6\end{bmatrix}`$

F₁ → F₁/21; F₂ → F₂/7:

$`\begin{bmatrix}1 & 0 & \frac{4}{7} & \frac{12}{7} \\ 0 & 1 & - \frac{5}{7} & \frac{6}{7}\end{bmatrix}`$

**Sistema compatible indeterminado (SCI): tiene infinitas soluciones.**

$`x = \frac{12}{7} - \frac{4 z}{7};`$ $`y = \frac{5 z}{7} + \frac{6}{7},`$ con $`z`$ libre.

**Los planos se cortan en una recta.**

**3)** La normal de π₂ es $`(1,2,0)\times(0,3,1)=(2,-1,3)`$ y su ecuación es $`2x-y+3z=4,`$ la misma que la de π₁. **Son el mismo plano**: la intersección es todo el plano.

#### D. Una recta y un plano

**1)** Al reemplazar la recta en el plano queda $`3 t + 3 = 5,`$ o sea $`t = \frac{2}{3}.`$ **Se cortan en el punto (5/3, 1/3, 2).**

**2)** Al reemplazar la recta en el plano, el parámetro se cancela y queda $`7 = 4,`$ que es falso: **la recta es paralela al plano y no lo corta**.

**3)** Al reemplazar la recta en el plano, el parámetro se cancela y queda $`3 = 3,`$ que siempre se cumple: **la recta está contenida en el plano**.

#### E. Tres planos

**1)** La segunda ecuación es el doble de la primera y la tercera es su opuesta. **Los tres son el mismo plano** y la intersección es todo el plano.

**2)** Las normales son proporcionales. Dividiendo por 2 la segunda y por −1 la tercera, quedan $`2x+y-3z`$ igual a 4, a 6 y a −5. **Son tres planos paralelos distintos**: no hay intersección.

**3)** La segunda ecuación es el doble de la primera: son el mismo plano, y el tercero no es paralelo. Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & 3 & -1 & 2 \\ 2 & 6 & -2 & 4 \\ 3 & -1 & 2 & 5\end{bmatrix}`$

F₂ → F₂ − 2F₁; F₃ → F₃ − 3F₁:

$`\begin{bmatrix}1 & 3 & -1 & 2 \\ 0 & 0 & 0 & 0 \\ 0 & -10 & 5 & -1\end{bmatrix}`$

F₂ ↔ F₃; F₂ → −F₂:

$`\begin{bmatrix}1 & 3 & -1 & 2 \\ 0 & 10 & -5 & 1 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → 10F₁ − 3F₂:

$`\begin{bmatrix}10 & 0 & 5 & 17 \\ 0 & 10 & -5 & 1 \\ 0 & 0 & 0 & 0\end{bmatrix}`$

F₁ → F₁/10; F₂ → F₂/10:

$`\begin{bmatrix}1 & 0 & \frac{1}{2} & \frac{17}{10} \\ 0 & 1 & - \frac{1}{2} & \frac{1}{10} \\ 0 & 0 & 0 & 0\end{bmatrix}`$

**Sistema compatible indeterminado (SCI): tiene infinitas soluciones.**

$`x = \frac{17}{10} - \frac{z}{2};`$ $`y = \frac{z}{2} + \frac{1}{10},`$ con $`z`$ libre.

**La intersección es una recta.**

**4)** Escribimos la matriz ampliada y reducimos por filas:

$`\begin{bmatrix}1 & -1 & 1 & 2 \\ 2 & 1 & -1 & 1 \\ 1 & 2 & 2 & 9\end{bmatrix}`$

F₂ → F₂ − 2F₁; F₃ → F₃ − F₁:

$`\begin{bmatrix}1 & -1 & 1 & 2 \\ 0 & 3 & -3 & -3 \\ 0 & 3 & 1 & 7\end{bmatrix}`$

F₂ → F₂/3; F₃ → F₃ − 3F₂:

$`\begin{bmatrix}1 & -1 & 1 & 2 \\ 0 & 1 & -1 & -1 \\ 0 & 0 & 4 & 10\end{bmatrix}`$

F₃ → F₃/2:

$`\begin{bmatrix}1 & -1 & 1 & 2 \\ 0 & 1 & -1 & -1 \\ 0 & 0 & 2 & 5\end{bmatrix}`$

F₁ → 2F₁ − F₃; F₂ → 2F₂ + F₃:

$`\begin{bmatrix}2 & -2 & 0 & -1 \\ 0 & 2 & 0 & 3 \\ 0 & 0 & 2 & 5\end{bmatrix}`$

F₁ → F₁ + F₂:

$`\begin{bmatrix}2 & 0 & 0 & 2 \\ 0 & 2 & 0 & 3 \\ 0 & 0 & 2 & 5\end{bmatrix}`$

F₁ → F₁/2; F₂ → F₂/2; F₃ → F₃/2:

$`\begin{bmatrix}1 & 0 & 0 & 1 \\ 0 & 1 & 0 & \frac{3}{2} \\ 0 & 0 & 1 & \frac{5}{2}\end{bmatrix}`$

**Sistema compatible determinado (SCD): tiene solución única.**

$`x = 1,\quad y = \frac{3}{2},\quad z = \frac{5}{2}`$

**Verificación.** $`1 - \frac{3}{2} + \frac{5}{2} = 2;`$ $`2 \cdot 1 + \frac{3}{2} - \frac{5}{2} = 1;`$ $`1 + 2 \cdot \frac{3}{2} + 2 \cdot \frac{5}{2} = 9.`$

**Los tres planos se cortan en el punto (1, 3/2, 5/2).**

**5)** Simplificando, quedan $`x+y+z`$ igual a 1, a 2 y a −3. **Son tres planos paralelos distintos**: no hay intersección.

![Posiciones de los tres planos: el mismo plano, tres paralelos, una recta en común y un punto en común](img/4-26-planos.png)

</details>
