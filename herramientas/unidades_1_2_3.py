"""Contenido de las unidades 1, 2 y 3."""
from paginas import unidad, sec, ex, incisos, matrices, sistemas
from ayudas import *

a, b, c, d, k = s.symbols('a b c d k', real=True)
al, la = s.symbols('alpha lambda', real=True)

# =============================== UNIDAD 1 ===============================
unidad(1, 'Sistemas de ecuaciones lineales', '1.1 a 1.17')
sec('Lo que hay que saber', r'''- **Matriz ampliada:** los coeficientes del sistema y, en la última columna, los términos independientes.
- **Operaciones por filas** (no cambian las soluciones): intercambiar dos filas, multiplicar una fila por un número distinto de cero y sumarle a una fila un múltiplo de otra. Escribimos F₂ → F₂ − 3F₁ para decir «a la fila 2 le resto tres veces la fila 1». Si en un paso hay varias operaciones, se hacen en orden, de izquierda a derecha.
- **Gauss** deja ceros debajo de cada pivote; **Gauss–Jordan** también deja ceros arriba y pivotes iguales a 1.
- **Rango:** cantidad de filas no nulas de la matriz escalonada.

Con $n$ incógnitas, matriz de coeficientes $A$ y matriz ampliada $[A|b]$:

| Tipo de sistema | Soluciones | Condición |
|---|---|---|
| Compatible determinado (**SCD**) | una sola | rango de A = rango de la ampliada = n |
| Compatible indeterminado (**SCI**) | infinitas | rango de A = rango de la ampliada, menor que n |
| Incompatible | ninguna | los rangos son distintos |

Un sistema **homogéneo** (todos los términos independientes son cero) siempre tiene al menos la solución nula, llamada trivial.''')
sec('Problemas básicos')

ex('1.1', r'¿La terna $(8,1,2)$ cumple la ecuación $x+2y-3z=4$?', r'Reemplazamos: $8+2\cdot 1-3\cdot 2=4$. **Sí, es solución.**')
ex('1.2', r'¿Cuáles de estos vectores cumplen $x_1+2x_2-4x_3+x_4=3$? $u=(3,2,1,0)$ y $v=(1,2,4,5)$.',
   r'''Con $u$: $3+4-4+0=3$. **Sí, es solución.**

Con $v$: $1+4-16+5=-6\neq 3$. **No es solución.**''')

single = [([[2, -4]], [0], 'xy'), ([[3, Q(-1, 2)]], [9], 'xy'), ([[1, 1, 1]], [1], 'xyz'), ([[13, -26, 39]], [13], 'x')]
desp = [r'Despejamos: $x=2y$, con $y$ libre.', r'Despejamos: $x=3+\frac{y}{6}$, con $y$ libre.', r'Despejamos: $x=1-y-z$, con $y$ y $z$ libres.',
        r'Dividimos por 13: $x_1-2x_2+3x_3=1$. Despejamos: $x_1=1+2x_2-3x_3$, con $x_2$ y $x_3$ libres.']
ex('1.3', 'Hallá todas las soluciones de cada ecuación y mostrá tres de ellas.\n\n' + sistemas(single),
   incisos(t + ' Dándoles a las variables libres los valores 0, 1 y 2: ' + ejemplos(A, B, v) + '.' for t, (A, B, v) in zip(desp, single)))

systems4 = [([[1, -2], [3, 4], [2, -1]], [0, -1, 3], 'x'), ([[1, 0, 1], [-1, 2, -1]], [1, 3], 'x'), ([[1, 0, 1, 0, 0], [0, 2, -1, 0, 1], [0, 0, 2, 1, 0]], [1, 2, 3], 'x'), ([[1, 0], [0, 1]], [1, 2], 'x')]
ex('1.4', 'Escribí la matriz ampliada de cada sistema.\n\n' + sistemas(systems4, 'a'),
   'Cada ecuación es una fila. Si una incógnita no aparece, su coeficiente es 0.\n\n' + incisos((m(M(A).row_join(M(B))) for A, B, _ in systems4), 'a'))

aug5 = [[[1, 0, -1, 2], [2, 1, 1, 3], [0, -1, 2, 4]], [[1, 0, 0], [0, 1, 0], [1, -1, 1]], [[1, 2, 3, 4, 5], [5, 4, 3, 2, 1]], [[1, 0, 0, 0, 1], [0, 1, 0, 0, 2], [0, 0, 1, 0, 3], [0, 0, 0, 1, 4]]]
ex('1.5', 'Escribí un sistema que tenga cada una de estas matrices ampliadas.\n\n' + matrices(aug5),
   'La última columna son los términos independientes; cada una de las otras corresponde a una incógnita.\n\n' + incisos(eqs(M(A)[:, :-1], M(A)[:, -1]) for A in aug5))

ex('1.6', '¿Cuáles de estas matrices están en forma escalonada por filas?\n\n' + matrices([
    [[1, 2, 3], [0, 0, 0], [0, 0, 1]], [[1, -7, 5, 5], [0, 1, 3, 2]], [[1, 1, 0], [0, 1, 0], [0, 0, 0]], [[1, 3, 0, 2, 0], [1, 0, 2, 2, 0], [0, 0, 0, 0, 1], [0, 0, 0, 0, 0]], [[2, 3, 4], [0, 1, 2], [0, 0, 3]], [[0, 0, 0], [0, 0, 0], [0, 0, 0]]]),
   'Hay que mirar dos cosas: que las filas nulas estén al final y que cada pivote esté más a la derecha que el de la fila de arriba.\n\n' + incisos([
    '**No:** hay una fila nula arriba de una que no lo es.', '**Sí:** los pivotes están en las columnas 1 y 2.', '**Sí:** los pivotes avanzan y la fila nula está al final.',
    '**No:** las dos primeras filas tienen el pivote en la columna 1.', '**Sí:** los pivotes son 2, 1 y 3. Acá no pedimos que valgan 1; algunos libros sí lo exigen.', '**Sí:** la matriz nula cumple las dos condiciones.']))
ex('1.7', '¿Cuáles de estas matrices están en forma escalonada **reducida** por filas?\n\n' + matrices([
    [[1, 0, 0], [0, 0, 0], [0, 0, 1]], [[0, 1, 0], [1, 0, 0], [0, 0, 0]], [[1, 1, 0], [0, 1, 0], [0, 0, 0]], [[1, 2, 0, 3, 0], [0, 0, 1, 1, 0], [0, 0, 0, 0, 1], [0, 0, 0, 0, 0]], [[1, 0, 0, 5], [0, 0, 1, 3], [0, 1, 0, 4]], [[1, 0, 3, 1], [0, 1, 2, 4]]]),
   'Además de ser escalonada, cada pivote tiene que valer 1 y ser el único número distinto de cero de su columna.\n\n' + incisos([
    '**No:** hay una fila nula en el medio.', '**No:** el pivote de la fila 2 está a la izquierda del de la fila 1.', '**No:** arriba del pivote de la columna 2 hay un 1.',
    '**Sí:** los pivotes están en las columnas 1, 3 y 5, valen 1 y están solos en su columna.', '**No:** los pivotes están en las columnas 1, 3 y 2, desordenados.', '**Sí:** los pivotes están en las columnas 1 y 2, valen 1 y están solos en su columna.']))

sys8 = [([[-6, 2], [1, 1]], [2, 5], 'xy'), ([[2, -1], [4, 5]], [3, 7], 'xy'), ([[-6, 2], [-6, -4]], [2, -2], 'xy'), ([[6, 2], [3, 1]], [1, 2], 'xy'),
        ([[0, -1, -1], [1, 0, 1], [3, 2, 0]], [7, 2, -5], 'x'), ([[1, 1, -1], [2, -4, 3], [-5, 13, -10]], [0, 0, 0], 'x'),
        ([[1, 2, 0], [2, 3, -2], [-1, 0, 6]], [-3, -10, 9], 'xyz'), ([[1, 3, -1], [-2, 1, 3], [4, 2, 1]], [4, 9, 11], 'xyz'),
        ([[1, 2, -1], [2, 5, 2], [1, 4, 7]], [4, 9, 6], 'xyz'), ([[0, 1, -2], [2, -1, 1], [4, -1, 0]], [-5, -2, -4], 'xyz'),
        ([[1, 0, 1], [1, 1, -1], [1, -1, 3]], [0, 0, 0], 'xyz'), ([[1, 1, 2], [-1, -2, 3], [3, -7, 4]], [8, 1, 10], 'x'),
        ([[2, 2, 2], [-2, 5, 2], [-7, 7, 1]], [0, 0, 0], 'x'), ([[1, -1, 2, -1], [2, 1, -2, -2], [-1, 2, -4, 1], [3, 0, 0, -3]], [-1, -2, 1, -3], 'xyzw'),
        ([[2, -3], [2, 1], [3, 2]], [-2, 1, 1], 'x'), ([[3, 2, -1], [5, 3, 2], [3, 1, 3], [11, 7, 0]], [-15, 0, 11, -30], 'x'),
        ([[4, -8], [3, -6], [-2, 4]], [12, 9, -6], 'x'), ([[5, 2, 6], [-2, 1, 3]], [0, 0], 'x'), ([[1, -2, 1, -4], [1, 3, 7, 2], [1, -12, -11, -16]], [1, 2, 5], 'x')]
ex('1.8', 'Resolvé cada sistema por Gauss o Gauss–Jordan y clasificalo según la cantidad de soluciones.\n\n' + sistemas(sys8),
   '\n\n'.join(f'#### Inciso {i+1}\n\n' + solve_system(A, B, v) for i, (A, B, v) in enumerate(sys8)))

word = [
    ('Gaseosas y aguas', r'Llamamos $x$ al precio de una gaseosa e $y$ al de un agua, en pesos.', [[5, 4], [4, 6]], [705, 760], 'xy', 'Cada gaseosa costaba **85 pesos** y cada agua, **70 pesos**.'),
    ('Habitaciones', r'Llamamos $x$ a la cantidad de habitaciones dobles e $y$ a la de simples.', [[1, 1], [2, 1]], [50, 87], 'xy', 'Hay **37 habitaciones dobles y 13 simples**.'),
    ('Conejos y gallinas', r'Llamamos $x$ a la cantidad de conejos (4 patas) e $y$ a la de gallinas (2 patas).', [[1, 1], [4, 2]], [61, 196], 'xy', 'Hay **37 conejos y 24 gallinas**.'),
    ('Camiones', r'Llamamos $x$, $y$, $z$ a la cantidad de camiones grandes, medianos y chicos. Usamos toneladas para la carga.', [[1, 1, 1], [15, 10, 5], [400, 300, 100]], [60, 475, 12500], 'xyz', 'La empresa tiene **5 camiones grandes, 25 medianos y 30 chicos**.'),
    ('Supermercado', r'Llamamos $x$ al precio del litro de vino, $y$ al del kilo de jamón y $z$ al del litro de aceite. Pasamos todas las incógnitas al primer miembro.', [[24, 6, 12], [-3, 0, 1], [-4, 1, -4]], [156, 0, 0], 'xyz', 'El litro de vino cuesta **1 peso**; el kilo de jamón, **16 pesos**; y el litro de aceite, **3 pesos**.'),
    ('Personas', r'Llamamos $x$, $y$, $z$ a la cantidad de hombres, mujeres y niños.', [[1, 1, 1], [1, 1, -2], [1, 3, -2]], [30, 0, 20], 'xyz', 'Hay **10 hombres, 10 mujeres y 10 niños**.')]
ex('1.9', 'Planteá un sistema para cada situación y resolvelo por Gauss o Gauss–Jordan.\n\n' + incisos([
    '5 gaseosas y 4 aguas cuestan 705 pesos; 4 gaseosas y 6 aguas, 760 pesos. ¿Cuánto cuesta cada una?',
    'Un hotel tiene 50 habitaciones, dobles (dos camas) y simples (una cama), y 87 camas en total. ¿Cuántas hay de cada tipo?',
    'Entre conejos y gallinas se cuentan 61 cabezas y 196 patas. ¿Cuántos animales hay de cada especie?',
    'Una empresa tiene 60 camiones. Cada día, los grandes llevan 15 toneladas y hacen 400 km; los medianos, 10 toneladas y 300 km; los chicos, 5 toneladas y 100 km. Entre todos llevan 475 toneladas y hacen 12 500 km por día. ¿Cuántos hay de cada modelo?',
    'Se pagan 156 pesos por 24 litros de vino, 6 kg de jamón y 12 litros de aceite. El litro de aceite vale el triple que el de vino, y el kilo de jamón vale lo mismo que 4 litros de aceite más 4 de vino. ¿Cuánto cuesta cada producto?',
    'En un grupo de 30 personas, hombres y mujeres juntos son el doble que los niños. Además, los hombres más el triple de las mujeres superan en 20 al doble de los niños. ¿Cuántos hay de cada uno?']),
   '\n\n'.join(f'#### {i+1}) {t}\n\n{inc} El sistema es:\n\n{eqs(A, B, v)}\n\n{solve_system(A, B, v)}\n\n{fin}' for i, (t, inc, A, B, v, fin) in enumerate(word)))

ex('1.10', 'Sin resolverlos, decidí cuáles de estos sistemas homogéneos tienen soluciones no triviales (distintas de la nula).\n\n' + sistemas([
    ([[1, 3, 5, 1], [4, -7, -3, -1], [3, 2, 7, 8]], [0, 0, 0], 'x'), ([[1, 2, 3], [0, 1, 4], [0, 0, 5]], [0, 0, 0], 'x'),
    ([[s.Symbol('a_11'), s.Symbol('a_12'), s.Symbol('a_13')], [s.Symbol('a_21'), s.Symbol('a_22'), s.Symbol('a_23')]], [0, 0], 'x'), ([[1, 1], [2, 2]], [0, 0], 'x')]),
   'Un sistema homogéneo tiene soluciones no triviales cuando queda al menos una variable libre, es decir, cuando el rango es menor que la cantidad de incógnitas.\n\n' + incisos([
    '**Sí:** hay 3 ecuaciones y 4 incógnitas, así que el rango es como mucho 3 y sobra una variable.',
    '**No:** ya está escalonado y tiene un pivote por incógnita. La última ecuación da $x_3=0$, y subiendo se anulan las demás.',
    '**Sí:** hay 2 ecuaciones y 3 incógnitas, cualesquiera sean los coeficientes.', '**Sí:** la segunda ecuación es el doble de la primera, así que el rango es 1 y hay 2 incógnitas.']))

hom = [([[2, 1, 3], [1, 2, 0], [0, 1, 1]], [0] * 3, 'x'), ([[3, 1, 1, 1], [5, -1, 1, -1]], [0] * 2, 'x'), ([[2, -4, 1, 1], [1, -5, 2, 0], [0, -2, -2, -1], [1, 3, 0, 1], [1, -2, -1, 1]], [0] * 5, 'x'), ([[1, 6, -2], [2, -4, 1]], [0] * 2, 'xyz')]
ex('1.11', 'Resolvé estos sistemas homogéneos.\n\n' + sistemas(hom), '\n\n'.join(f'#### Inciso {i+1}\n\n' + solve_system(A, B, v) for i, (A, B, v) in enumerate(hom)))

sec('Problemas avanzados', 'Cuando hay un parámetro, hay que estudiar aparte los valores que anulan un pivote.')
ex('1.12', r'''Se sabe que $\left(\frac{5}{2},-1,\frac{5}{2}\right)$ es solución del sistema

$x+y-z=-1$; $-\alpha x-(\alpha+1)y+(\alpha+2)z=8$; $-x-y+3z=6$

**1)** Hallá $\alpha$. **2)** Decidí si esa es la única solución.''',
   r'''**1)** Reemplazamos la solución en la segunda ecuación:

$-\frac{5}{2}\alpha+(\alpha+1)+\frac{5}{2}(\alpha+2)=8$

Queda $\alpha+6=8$, entonces **α = 2**.

**2)** Con α = 2 resolvemos el sistema. ''' + solve_system([[1, 1, -1], [-2, -3, 4], [-1, -1, 3]], [-1, 8, 6], 'xyz', comprobar=False) + '\n\nEntonces **sí, es la única solución**.')
ex('1.13', r'''Dado el sistema $2kx-3y+z=7$; $-x+ky-3z=0$; $9x+2y-2z=7$:

**1)** Hallá $k$ sabiendo que $(1,2,3)$ es solución. **2)** Resolvelo para $k=2$.''',
   r'''**1)** Reemplazamos en la primera ecuación: $2k-6+3=7$, entonces **k = 5**. Con ese valor también se cumplen las otras dos: $-1+10-9=0$ y $9+4-6=7$.

**2)** ''' + solve_system([[4, -3, 1], [-1, 2, -3], [9, 2, -2]], [7, 0, 7], 'xyz'))
A = M([[-2, 3, 5], [4, -2, -8], [2, -1, k]]); assert s.expand(A.det() + 8 * (k + 4)) == 0
ex('1.14', r'''Para el sistema $-2x+3y+5z=2$; $4x-2y-8z=2$; $2x-y+kz=-1$, hallá los valores de $k$ que lo hacen:

**1)** compatible determinado; **2)** compatible indeterminado; **3)** incompatible.''',
   r'''Escalonamos la matriz ampliada:

''' + m([[-2, 3, 5, 2], [4, -2, -8, 2], [2, -1, k, -1]]) + '\n\nF₃ → 2F₃ − F₂; F₂ → F₂ + 2F₁:\n\n' + m([[-2, 3, 5, 2], [0, 4, 2, 6], [0, 0, 2 * k + 8, -4]]) + r'''

La última fila dice $(2k+8)z=-4$. Todo depende de si $2k+8$ es cero, y eso pasa cuando $k=-4$.

**1)** Si $k\neq -4$, hay tres pivotes: **SCD**.

**2)** **Ningún valor de k** da infinitas soluciones, porque la última fila nunca queda $0=0$.

**3)** Si $k=-4$, la última fila dice $0=-4$: **incompatible**.''')
assert s.expand(M([[1, 2, -3], [3, -1, 5], [4, 1, a**2 - 14]]).det() + 7 * (a**2 - 16)) == 0
ex('1.15', r'''Para el sistema $x+2y-3z=4$; $3x-y+5z=2$; $4x+y+(a^2-14)z=a+2$, hallá los valores de $a$ para los que:

**1)** no tiene solución; **2)** tiene solución única; **3)** tiene infinitas soluciones.''',
   r'''A la tercera ecuación le restamos las otras dos. Se cancelan $x$ e $y$ y queda:

$(a^2-16)z=a-4$, o sea $(a-4)(a+4)z=a-4$

**1)** Si $a=-4$, dice $0=-8$: **no tiene solución**.

**2)** Si $a\neq 4$ y $a\neq -4$, podemos despejar $z$, y con las otras dos ecuaciones salen $x$ e $y$: **solución única**.

**3)** Si $a=4$, dice $0=0$. Quedan dos ecuaciones independientes para tres incógnitas: **infinitas soluciones**.''')
ex('1.16', r'''**1)** Demostrá que, si $ad-bc\neq 0$, la forma escalonada reducida de ''' + m([[a, b], [c, d]]) + r''' es la identidad.

**2)** Usalo para probar que entonces el sistema $ax+by=k$; $cx+dy=l$ tiene solución única.''',
   r'''**1)** Separamos en dos casos.

*Si* $a\neq 0$: con F₂ → F₂ − (c/a)F₁ la segunda fila queda $\left(0,\ \frac{ad-bc}{a}\right)$. Ese segundo número no es cero porque $ad-bc\neq 0$. Hay dos pivotes: los dividimos para que valgan 1 y anulamos lo que está arriba del segundo. Queda la identidad.

*Si* $a=0$: la condición dice $-bc\neq 0$, entonces $b\neq 0$ y $c\neq 0$. Intercambiamos las filas: ''' + m([[c, d], [0, b]]) + r'''. Otra vez hay dos pivotes no nulos y se llega a la identidad.

**2)** Aplicamos esas mismas operaciones a la matriz ampliada. A la izquierda queda la identidad y a la derecha dos números $p$ y $q$. El sistema equivale a $x=p$; $y=q$, que tiene **exactamente una solución**.''')
ex('1.17', r'¿Para qué valores de $\lambda$ el sistema $(\lambda-3)x+y=0$; $x+(\lambda-3)y=0$ tiene soluciones no triviales?',
   r'''Por el ejercicio anterior, si $ad-bc\neq 0$ la única solución es la nula. Buscamos entonces cuándo se anula:

$(\lambda-3)^2-1=0$, o sea $\lambda-3=1$ o $\lambda-3=-1$

**λ = 4 o λ = 2.** En los dos casos una ecuación es múltiplo de la otra, así que hay soluciones no triviales: con λ = 4 queda $y=-x$, y con λ = 2 queda $y=x$.''')

# =============================== UNIDAD 2 ===============================
unidad(2, 'Matrices', '2.1 a 2.12')
sec('Lo que hay que saber', r'''- **Suma:** solo se pueden sumar matrices del mismo tamaño.
- **Producto:** $AB$ existe cuando la cantidad de columnas de $A$ es igual a la de filas de $B$. Si $A$ es de $m\times n$ y $B$ de $n\times p$, el resultado es de $m\times p$.
- **El orden importa:** en general $AB\neq BA$.
- **Traspuesta:** $A^T$ cambia filas por columnas, y $(AB)^T=B^TA^T$.
- **Inversa:** $A^{-1}$ cumple $AA^{-1}=I$. Se calcula reduciendo $[A|I]$ hasta llegar a $[I|A^{-1}]$. Si no aparece la identidad, no hay inversa.

Una matriz cuadrada se llama **idempotente** si $A^2=A$, **involutiva** si $A^2=I$, **simétrica** si $A^T=A$ y **antisimétrica** si $A^T=-A$.''')
sec('Problemas básicos')
ex('2.1', r'''$A$ y $B$ son de $4\times 5$, $C$ de $5\times 2$, $D$ de $4\times 2$ y $E$ de $5\times 4$. Decidí si cada expresión está definida y, si lo está, de qué tamaño es el resultado.

''' + incisos(['$BA$', '$AC+D$', '$AE+B$', '$AB+B$', '$E(A+B)$', '$E(AC)$']),
   incisos(['**No:** $B$ tiene 5 columnas y $A$ tiene 4 filas.', r'**Sí:** $AC$ es de $4\times 2$, igual que $D$. Resultado: $4\times 2$.', r'**No:** $AE$ es de $4\times 4$ y $B$ de $4\times 5$, no se pueden sumar.',
            '**No:** $AB$ no existe, porque $A$ tiene 5 columnas y $B$ tiene 4 filas.', r'**Sí:** $A+B$ es de $4\times 5$. Resultado: $5\times 5$.', r'**Sí:** $AC$ es de $4\times 2$. Resultado: $5\times 2$.']))
A = M([[3, 0], [-1, 2], [1, 1]]); B = M([[4, -1], [0, 2]]); C = M([[1, 4, 2], [3, 1, 5]]); D = M([[1, 5, 2], [-1, 0, 1], [3, 2, 4]]); E = M([[6, 1, 3], [-1, 1, 2], [4, 1, 3]])
ex('2.2', 'Dadas las matrices\n\n' + '\n\n'.join(math(n + ' = ' + mat(z)) for n, z in zip('ABCDE', (A, B, C, D, E))) + '\n\ncalculá:\n\n' + incisos(['$AB$', '$D+E$', '$D-E$', '$DE$', '$ED$', '$-7B$']),
   'Cada entrada de un producto es una fila de la primera matriz por una columna de la segunda. Por ejemplo, la entrada de la fila 1 y columna 1 de $AB$ es $3\\cdot 4+0\\cdot 0=12$.\n\n'
   + incisos(math(n + ' = ' + mat(z)) for n, z in [('AB', A * B), ('D+E', D + E), ('D-E', D - E), ('DE', D * E), ('ED', E * D), ('-7B', -7 * B)]) + '\n\nNotá que $DE\\neq ED$.')
ex('2.3', 'Con las matrices del ejercicio 2.2, calculá lo que se pueda:\n\n' + incisos(['$3C-D$', '$(3E)D$', '$(AB)C$', '$A(BC)$', '$(4B)C+2B$', '$D+E^2$'], 'a'),
   incisos([r'**No se puede:** $3C$ es de $2\times 3$ y $D$ de $3\times 3$.', 'Es el triple de $ED$: ' + m(3 * E * D), m(A * B * C), m(A * (B * C)) + '. Da lo mismo que el inciso anterior, porque el producto es asociativo.',
            r'**No se puede:** $(4B)C$ es de $2\times 3$ y $2B$ de $2\times 2$.', 'Primero ' + math('E^2 = ' + mat(E**2)) + '. Entonces ' + math('D+E^2 = ' + mat(D + E**2))], 'a'))
A = M([[3, -2, 7], [6, 5, 4], [0, 4, 9]]); B = M([[6, -2, 4], [0, 1, 3], [7, 7, 5]])
ex('2.4', 'Dadas ' + math('A = ' + mat(A)) + ' y ' + math('B = ' + mat(B)) + ', calculá **sin hacer los productos completos**:\n\n' + incisos(['la primera fila de $AB$', 'la tercera fila de $AB$', 'la segunda columna de $AB$', 'la primera columna de $BA$', 'la tercera fila de $AA$', 'la tercera columna de $AA$'], 'a'),
   'Una fila del producto usa solo esa fila de la primera matriz. Una columna del producto usa solo esa columna de la segunda.\n\n' + incisos([
       math(mat(A[0, :]) + ' B = ' + mat(A[0, :] * B)), math(mat(A[2, :]) + ' B = ' + mat(A[2, :] * B)), math('A ' + mat(B[:, 1]) + ' = ' + mat(A * B[:, 1])),
       math('B ' + mat(A[:, 0]) + ' = ' + mat(B * A[:, 0])), math(mat(A[2, :]) + ' A = ' + mat(A[2, :] * A)), math('A ' + mat(A[:, 2]) + ' = ' + mat(A * A[:, 2]))], 'a'))
i4 = [[1, 3, -5, 7], [0, 1, 2, -3], [0, 0, 1, 2], [0, 0, 0, 1]]
ex('2.5', 'Hallá, si existe, la inversa de cada matriz.\n\n' + '\n\n'.join(math(n + ' = ' + mat(z)) for n, z in [('A', [[1, 2], [2, 5]]), ('B', [[1, 2], [2, a]]), ('C', [[1, 2, 3], [2, 5, 7], [-2, -4, -5]]), ('D', i4)]),
   '**Matriz A.** ' + inv([[1, 2], [2, 5]]) + '\n\n**Matriz B.** Con F₂ → F₂ − 2F₁ la segunda fila queda $(0,\\ a-4)$.\n\n- Si $a=4$, aparece una fila de ceros: **no tiene inversa**.\n- Si $a\\neq 4$, seguimos reduciendo y resulta ' + math('B^{-1} = ' + r'\frac{1}{a-4}' + mat([[a, -2], [-2, 1]])) + '.\n\n**Matriz C.** ' + inv([[1, 2, 3], [2, 5, 7], [-2, -4, -5]]) + '\n\n**Matriz D.** ' + inv(i4))
assert (M([[1, 2], [2, a]]) * M([[a, -2], [-2, 1]]) / (a - 4)).applyfunc(s.simplify) == s.eye(2)
sec('Problemas avanzados')
ex('2.6', 'Hallá $a$, $b$, $c$ y $d$ si ' + math(r'\begin{bmatrix}a-b & b+c \\ 3d+c & 2a-4d\end{bmatrix} = ' + mat([[8, 1], [7, 6]])) + '.',
   'Dos matrices son iguales cuando coinciden entrada por entrada. Queda el sistema $a-b=8$; $b+c=1$; $c+3d=7$; $2a-4d=6$. ' + solve_system([[1, -1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 3], [2, 0, 0, -4]], [8, 1, 7, 6], 'abcd'))
sol = {a: 2, b: 4, c: -Q(1, 4), d: Q(3, 2)}
assert (3 * M([[a, b], [c, d]]) - M([[a, 6], [-1, -d]]) - M([[4, a + b], [c + d - 1, 2 * d + 3]])).subs(sol) == s.zeros(2)
ex('2.7', 'Hallá, si existen, $a$, $b$, $c$ y $d$ que cumplan\n\n' + math(r'3\begin{bmatrix}a & b \\ c & d\end{bmatrix} = \begin{bmatrix}a & 6 \\ -1 & -d\end{bmatrix} + \begin{bmatrix}4 & a+b \\ c+d-1 & 2d+3\end{bmatrix}'),
   r'''Igualamos entrada por entrada:

- $3a=a+4$, entonces $a=2$.
- $3d=-d+2d+3$, entonces $2d=3$ y $d=\frac{3}{2}$.
- $3b=6+a+b$, entonces $2b=8$ y $b=4$.
- $3c=-1+c+d-1$, entonces $2c=d-2=-\frac{1}{2}$ y $c=-\frac{1}{4}$.

**a = 2, b = 4, c = −1/4, d = 3/2.**''')
A = M([[2, -1, 4], [3, 1, 2]]); B = M([[2, 0], [1, 4], [-1, 6]])
ex('2.8', r'Hallá la matriz $X$ de $2\times 3$ que cumple $2X-5A=5X+B^T$, con ' + math('A = ' + mat(A)) + ' y ' + math('B = ' + mat(B)) + '.',
   'Juntamos las $X$: $-3X=5A+B^T$, entonces $X=-\\frac{1}{3}(5A+B^T)$.\n\n' + math('5A+B^T = ' + mat(5 * A) + ' + ' + mat(B.T) + ' = ' + mat(5 * A + B.T)) + '\n\n' + math('X = ' + mat(-(5 * A + B.T) / 3)))
ex('2.9', 'Hallá $a$ y $b$ para que ' + math('A = ' + mat([[2, -1], [a, b]])) + ' sea idempotente.',
   'Tiene que cumplirse $A^2=A$. Calculamos ' + math('A^2 = ' + mat([[4 - a, -2 - b], [2 * a + a * b, b**2 - a]])) + r''' e igualamos la primera fila con la de $A$:

- $4-a=2$, entonces $a=2$.
- $-2-b=-1$, entonces $b=-1$.

Con esos valores la segunda fila también coincide: $2a+ab=4-2=2$ y $b^2-a=1-2=-1$. **a = 2 y b = −1.**''')
A = M([[-1, 3, 5], [1, -3, -5], [-1, 3, 5]]); B = M([[-1, -1, -1], [0, 1, 0], [0, 0, 1]]); D = M([[-1, 0], [0, 4]]); E = M([[0, 5], [7, 0]])
assert A**2 == A and B**2 == s.eye(3)
ex('2.10', 'Decidí si cada afirmación es verdadera o falsa y justificá.\n\n' + incisos([math('A = ' + mat(A)) + ' es idempotente.', math('B = ' + mat(B)) + ' es involutiva.', 'Si $A$ y $B$ no son nulas y se pueden multiplicar, entonces $AB$ no es nula.', math('A = ' + mat(D)) + ' y ' + math('B = ' + mat(E)) + ' conmutan.'], 'a'),
   incisos(['**Verdadera.** Al multiplicar $A$ por sí misma se obtiene otra vez $A$.', '**Verdadera.** Al multiplicar $B$ por sí misma se obtiene la identidad.',
            '**Falsa.** Por ejemplo, ' + math(mat([[1, 0], [0, 0]]) + mat([[0, 0], [0, 1]]) + ' = ' + mat([[0, 0], [0, 0]])) + ' y ninguna de las dos es nula.',
            '**Falsa.** ' + math('AB = ' + mat(D * E)) + ', pero ' + math('BA = ' + mat(E * D)) + '.'], 'a'))
ex('2.11', 'Demostrá, para matrices de los tamaños que correspondan:\n\n' + incisos(['$A+A^T$ es simétrica, si $A$ es cuadrada.', 'Si una matriz es involutiva, es igual a su inversa.', '$A-A^T$ es antisimétrica, si $A$ es cuadrada.', r'$AA^T$ es simétrica, aunque $A$ sea de $m\times n$.',
    'Si $A$ es idempotente, entonces $(A-I)^2=I-A$.', 'Si $A$ y $B$ son idempotentes y conmutan, entonces $AB$ es idempotente.', '$A$ es involutiva si y solo si $(I-A)(I+A)=0$.'], 'a'),
   incisos(['Trasponemos: $(A+A^T)^T=A^T+(A^T)^T=A^T+A=A+A^T$. Da la misma matriz, así que es simétrica.', r'Si $A^2=I$, entonces $A\cdot A=I$. Eso dice justamente que la inversa de $A$ es $A$.',
            'Trasponemos: $(A-A^T)^T=A^T-A=-(A-A^T)$. Da la opuesta, así que es antisimétrica.', 'Trasponemos un producto invirtiendo el orden: $(AA^T)^T=(A^T)^TA^T=AA^T$.',
            'Desarrollamos: $(A-I)^2=A^2-A-A+I$. Como $A^2=A$, queda $A-2A+I=I-A$.', '$(AB)^2=ABAB$. Como $BA=AB$, eso es $AABB=A^2B^2=AB$.',
            'Desarrollamos: $(I-A)(I+A)=I+A-A-A^2=I-A^2$. Eso es la matriz nula exactamente cuando $A^2=I$.'], 'a'))
ex('2.12', incisos(['Desarrollá $(A+B)^2$ de manera que valga para matrices cuadradas cualesquiera del mismo tamaño.', 'Probá que, si $AB=BA$, entonces $(A+B)^2=A^2+2AB+B^2$.', r'¿Qué condición tienen que cumplir $A$ y $B$ para que $(A+B)^2\neq A^2+2AB+B^2$?'], 'a'),
   incisos(['$(A+B)^2=(A+B)(A+B)=A^2+AB+BA+B^2$. Los términos del medio no se pueden juntar, porque el orden importa.', 'Si $BA=AB$, los términos del medio son $AB+AB=2AB$, y queda $A^2+2AB+B^2$.',
            r'Restamos las dos expresiones: $(A+B)^2-(A^2+2AB+B^2)=BA-AB$. La diferencia no es nula exactamente cuando **las matrices no conmutan**: $AB\neq BA$.'], 'a'))

# =============================== UNIDAD 3 ===============================
unidad(3, 'Determinantes', '3.1 a 3.10')
sec('Lo que hay que saber', r'''El determinante es un número que se calcula para matrices cuadradas. En $2\times 2$ es $ad-bc$. En tamaños mayores se puede **desarrollar por una fila**: cada elemento se multiplica por su menor (el determinante que queda al tapar su fila y su columna), con signos alternados.

Para matrices de $n\times n$:

- $\det(AB)=\det A\cdot\det B$ y $\det(A^T)=\det A$.
- $\det(cA)=c^n\det A$: el número sale una vez **por cada fila**.
- $\det(A^{-1})=\frac{1}{\det A}$.
- $A$ tiene inversa si y solo si $\det A\neq 0$.
- Intercambiar dos filas cambia el signo; multiplicar una fila por $c$ multiplica el determinante por $c$; sumarle a una fila un múltiplo de otra **no lo cambia**.

**Error típico:** $\det(A+B)$ no es $\det A+\det B$.''')
sec('Problemas básicos')
mats = [[[3, -1], [2, 5]], [[0, 4], [-3, 2]], [[2, 1, 2], [0, 3, -1], [4, 1, 1]], [[2, 4, 3], [-1, 3, 1], [4, 1, 2]], [[1, 1, -2, 4], [0, 1, 1, 3], [2, 2, -4, 8], [3, 4, 2, -1]], [[-1, 1, 2, 1], [0, 3, 2, -1], [1, 4, 2, 1], [3, 1, 3, 2]]]
assert M(mats[4]).det() == 0
ex('3.1', 'Calculá el determinante de cada matriz.\n\n' + matrices(mats, 'a'),
   incisos([det(A) for A in mats[:4]] + ['La tercera fila es el doble de la primera, así que con F₃ → F₃ − 2F₁ aparece una fila de ceros. Entonces **el determinante es 0**, sin hacer más cuentas.', det(mats[5])], 'a'))
ex('3.2', r'''$A$ y $B$ son matrices de $3\times 3$ con $\det A=2$ y $\det B=4$. Calculá usando propiedades:

''' + incisos([r'$\det(3B^{-1})$', r'$\det(-2A^TB)$', r'$\det\left((3B^T)^{-1}\right)$', r'$\det\left(B^{-1}(A^T)^{-1}\right)$'], 'a'),
   incisos([r'$3^3\cdot\frac{1}{\det B}=\frac{27}{4}$', r'$(-2)^3\cdot\det A\cdot\det B=-8\cdot 2\cdot 4=-64$', r'$\frac{1}{\det(3B^T)}=\frac{1}{3^3\cdot 4}=\frac{1}{108}$', r'$\frac{1}{\det B}\cdot\frac{1}{\det A}=\frac{1}{4\cdot 2}=\frac{1}{8}$'], 'a'))
A = M([[1, -1, 2], [3, 1, 4], [0, -2, 5]]); B = M([[2, -2, 3], [al, -1, 4], [2, al, -2]])
assert A.det() == 16 and s.expand(B.det() - (3 * al**2 - 12 * al - 6)) == 0
ex('3.3', r'Hallá $\alpha$ para que $\det(AB)=-96$, con ' + math('A = ' + mat(A)) + ' y ' + math('B = ' + mat(B)) + '.',
   r'''No hace falta multiplicar las matrices, porque $\det(AB)=\det A\cdot\det B$.

Calculamos $\det A=16$ y $\det B=3\alpha^2-12\alpha-6$. Entonces:

$16(3\alpha^2-12\alpha-6)=-96$

Dividimos por 16: $3\alpha^2-12\alpha-6=-6$, o sea $3\alpha(\alpha-4)=0$. **α = 0 o α = 4.**''')
A = M([[-al, 2], [2 * al, 5]]); B = M([[-1, al], [0, -2]]); assert set(s.solve((A + B).det(), al)) == {-3, -Q(1, 2)}
ex('3.4', r'Hallá $\alpha$ para que $\det(A+B)=0$, con ' + math('A = ' + mat(A)) + ' y ' + math('B = ' + mat(B)) + '.',
   'El determinante de una suma no se puede separar, así que primero sumamos: ' + math(r'A+B = \begin{bmatrix}-\alpha-1 & \alpha+2 \\ 2\alpha & 3\end{bmatrix}') + r'''.

$3(-\alpha-1)-2\alpha(\alpha+2)=-2\alpha^2-7\alpha-3=0$

La ecuación $2\alpha^2+7\alpha+3=0$ tiene soluciones $\alpha=\frac{-7\pm\sqrt{25}}{4}$. **α = −3 o α = −1/2.**''')
A = M([[1, 2, 3], [0, -1, 0], [2, 3, 4]]); assert A.det() == 2
ex('3.5', 'Calculá $\\det C$ sabiendo que ' + math('A = ' + mat(A)) + r', que $B$ y $C$ son de $3\times 3$, que $\det B=4$ y que $\det(A^{-1}\,2BC^T)=-48$.',
   r'''Desarrollando por la segunda fila, $\det A=-1\cdot(1\cdot 4-3\cdot 2)=2$.

Por propiedades: $\det(A^{-1}\,2BC^T)=\frac{1}{2}\cdot 2^3\cdot 4\cdot\det C$ $=16\det C$.

Igualamos: $16\det C=-48$. **det C = −3.**''')
sec('Problemas avanzados')
ms = s.Matrix(3, 3, s.symbols('a b c d e f g h i')); r1, r2, r3 = [ms[i, :] for i in range(3)]; dm = ms.det()
qa = ms.T.as_mutable(); qa[:, 0] = 2 * qa[:, 0]; qb = M.vstack(r3, r1, 2 * r1 + r2); qc = M.vstack(r2, r1, -2 * r3 + r1)
assert [s.simplify(z.det() / dm) for z in (qa, qb, qc)] == [2, 1, 2]
ex('3.6', 'Si ' + math(r'\begin{vmatrix}a & b & c \\ d & e & f \\ g & h & i\end{vmatrix} = -10') + ', calculá usando propiedades:\n\n' + incisos([math(r'\begin{vmatrix}2a & d & g \\ 2b & e & h \\ 2c & f & i\end{vmatrix}'), math(r'\begin{vmatrix}g & h & i \\ a & b & c \\ 2a+d & 2b+e & 2c+f\end{vmatrix}'), math(r'\begin{vmatrix}d & e & f \\ a & b & c \\ -2g+a & -2h+b & -2i+c\end{vmatrix}')], 'a'),
   incisos([r'Es la traspuesta (no cambia el determinante) con la primera columna multiplicada por 2: $2\cdot(-10)$ = **−20**.',
            'A la tercera fila le sacamos el doble de la segunda, que no cambia el valor, y quedan las filas 3, 1, 2 de la original. Para ordenarlas hacen falta dos intercambios, así que el signo no cambia: **−10**.',
            r'A la tercera fila le restamos la segunda, que no cambia el valor, y queda $-2$ por la fila 3. Las otras dos están intercambiadas, lo que cambia el signo: $(-1)\cdot(-2)\cdot(-10)$ = **−20**.'], 'a'))
ex('3.7', r'''Decidí si cada afirmación es verdadera o falsa. Las matrices son de $n\times n$ y $|A|$ es el determinante de $A$.

''' + incisos(['$|A+B|=|A|+|B|$', 'Si $A$ es inversible, entonces $|A|=0$.', 'Si $A$ y $B$ son inversibles, entonces $AB$ también.', '$|AA^T|=|A|^2$', r'$|A|=\frac{1}{|A^{-1}|}$, si $A$ es inversible.', 'Si $|A|=|B|$, entonces $A=B$.',
               'Si $A$ y $B$ son inversibles, entonces $A+B$ también.', r'Si $A$ es inversible, entonces $\alpha A$ también, para todo $\alpha$ real.', 'Si $|A||B|=1$, entonces $B$ es la inversa de $A$.', 'Si $|A||B|=1$, entonces $A$ y $B$ son inversibles.'], 'a'),
   r'''Para mostrar que una afirmación es falsa alcanza un contraejemplo; acá son de $2\times 2$.

''' + incisos([r'**Falsa.** Con $A=B=I$: $|2I|=4$, pero $|I|+|I|=2$.', r'**Falsa.** Es al revés: es inversible cuando $|A|\neq 0$.', r'**Verdadera.** $|AB|=|A||B|$ es producto de dos números no nulos. Además, $(AB)^{-1}=B^{-1}A^{-1}$.', '**Verdadera.** $|AA^T|=|A||A^T|=|A||A|$.', '**Verdadera.** Sale de $|A||A^{-1}|=|I|=1$.',
              '**Falsa.** La identidad y ' + m([[2, 0], [0, Q(1, 2)]]) + ' tienen determinante 1 y son distintas.', '**Falsa.** $I$ y $-I$ son inversibles, pero su suma es la matriz nula.', r'**Falsa.** Con $\alpha=0$ queda la matriz nula.', '**Falsa.** Con $A=I$ y $B=$ ' + m([[2, 0], [0, Q(1, 2)]]) + ' el producto de determinantes es 1, pero $AB$ no es la identidad.', '**Verdadera.** Si el producto es 1, ninguno de los dos determinantes puede ser cero.'], 'a'))
A = M([[-al, al - 1, al + 1], [1, 2, 3], [2 - al, al + 3, al + 7]]); assert s.expand(A.det()) == 0
ex('3.8', r'¿Para qué valores de $\alpha$ **no** es inversible la matriz ' + math(r'\begin{bmatrix}-\alpha & \alpha-1 & \alpha+1 \\ 1 & 2 & 3 \\ 2-\alpha & \alpha+3 & \alpha+7\end{bmatrix}') + '?',
   r'''Miramos las filas: si a la primera le sumamos el doble de la segunda, da $(2-\alpha,\ \alpha+3,\ \alpha+7)$, que es la tercera.

Como una fila es combinación de las otras, el determinante es 0 siempre. **No es inversible para ningún valor de α**, es decir, la respuesta es: todos los reales.''')
A = M([[1, 1, 1], [2, k, 1], [3, 1, k]]); assert s.expand(A.det() - (k - 1) * (k - 4)) == 0
ex('3.9', 'Para el sistema $x+y+z=1$; $2x+ky+z=2$; $3x+y+kz=k+2$, hallá los valores de $k$ que lo hacen:\n\n' + incisos(['compatible determinado;', 'compatible indeterminado;', 'incompatible.'], 'a'),
   r'''Calculamos el determinante de la matriz de coeficientes: $k^2-5k+4=(k-1)(k-4)$.

**Si** $k\neq 1$ **y** $k\neq 4$, el determinante no es cero y hay solución única. Los otros dos valores se estudian aparte.

**Si** $k=1$. ''' + solve_system(A.subs(k, 1), [1, 2, 3], 'xyz') + '\n\n**Si** $k=4$. ' + solve_system(A.subs(k, 4), [1, 2, 6], 'xyz') + r'''

**Respuesta:** a) k ≠ 1 y k ≠ 4; b) k = 1; c) k = 4.''')
A = M([[1, 1, 1], [1, k, 1], [1, 1, k**2]]); assert s.expand(A.det() - (k - 1) * (k**2 - 1)) == 0
ex('3.10', '(Opcional) Lo mismo para el sistema $x+y+z=1$; $x+ky+z=1$; $x+y+k^2z=k$:\n\n' + incisos(['compatible determinado;', 'compatible indeterminado;', 'incompatible.'], 'a'),
   r'''Le restamos la primera ecuación a las otras dos:

$(k-1)y=0$; $(k^2-1)z=k-1$

**Si** $k\neq 1$ **y** $k\neq -1$, las dos se pueden despejar y hay solución única.

**Si** $k=1$, las dos dicen $0=0$. Queda solo $x+y+z=1$: infinitas soluciones, con $y$ y $z$ libres.

**Si** $k=-1$, la segunda dice $0=-2$: no hay solución.

**Respuesta:** a) k ≠ 1 y k ≠ −1; b) k = 1; c) k = −1.''')
