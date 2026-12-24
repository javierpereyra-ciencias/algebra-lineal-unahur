"""Contenido de los parciales y finales."""
from paginas import examen, ex, incisos, matrices
from ayudas import *

x = s.Symbol('x'); al = s.Symbol('alpha')

# =============================== PRIMER PARCIAL 2024 ===============================
examen('parciales/2024-primer-parcial', 'Primer parcial · 2024', 'Álgebra Lineal, primer cuatrimestre de 2024')
A = M([[1, 1, 1], [1, 3, 3], [1, 3, 4]]); b = M([1, 1, 1])
ex('1', '**a)** Hallá por Gauss–Jordan la inversa de ' + math('A = ' + mat(A)) + '. **b)** Usala para resolver ' + math('Ax = ' + mat(b)) + '.',
   '**a)** ' + inv(A) + '\n\n**b)** Multiplicamos: ' + math('x = A^{-1}b = ' + mat(A.inv() * b)) + '. Se ve directamente que cumple: $b$ es la primera columna de $A$.')
A = M([[2, 1, 0], [3, Q(5, 2), 1], [-2, 3, 0]]); E21 = s.eye(3); E21[1, 0] = -Q(3, 2); E31 = s.eye(3); E31[2, 0] = 1; E32 = s.eye(3); E32[2, 1] = -4; P = E32 * E31 * E21; U = P * A
assert U.is_upper
ex('2', 'Hallá las matrices elementales $E_{21}$, $E_{31}$ y $E_{32}$ que llevan a ' + math('A = ' + mat(A)) + ' a una forma triangular $U=E_{32}E_{31}E_{21}A$. Calculá también la matriz $M$ tal que $MA=U$.',
   'Cada matriz elemental es la identidad con una sola operación por filas hecha encima.\n\n'
   + '- Para anular el 3: F₂ → F₂ − (3/2)F₁. ' + math('E_{21} = ' + mat(E21)) + '\n- Para anular el −2: F₃ → F₃ + F₁. ' + math('E_{31} = ' + mat(E31)) + '\n\nHasta acá queda ' + m(E31 * E21 * A) + '.\n\n- Para anular el 4: F₃ → F₃ − 4F₂. ' + math('E_{32} = ' + mat(E32))
   + '\n\nMultiplicamos en ese orden, con la primera operación a la derecha:\n\n' + math('M = E_{32}E_{31}E_{21} = ' + mat(P)) + '\n\n' + math('U = MA = ' + mat(U)))
ex('3', r'''¿Cuáles de estos conjuntos son subespacios de $\mathbb{R}^3$? Demostralo o mostrá un contraejemplo.

**a)** Los vectores $(b_1,b_2,b_3)$ que cumplen $2b_1-b_2+3b_3=0$.

**b)** Los vectores $(b_1,b_2,b_3)$ que cumplen $b_1b_2=0$.''',
   r'''**a) Sí es subespacio.** Contiene al cero, porque $0-0+0=0$. Si $u$ y $v$ cumplen la ecuación, sumando las dos igualdades se ve que $u+v$ también la cumple. Y si $u$ la cumple, al multiplicar todo por $c$ se ve que $cu$ también.

**b) No es subespacio.** $(1,0,0)$ y $(0,1,0)$ están en el conjunto, pero su suma $(1,1,0)$ no, porque $1\cdot 1\neq 0$.''')
A = M([[1, -1, 2, 4, 6], [1, -1, 3, 7, 11], [0, 0, 1, 3, 5]]); b = M([1, 2, 1])
esp = [M([1, 1, 0, 0, 0]), M([2, 0, -3, 1, 0]), M([4, 0, -5, 0, 1])]; part = M([-1, 0, 1, 0, 0])
assert A * part == b and all(A * v == s.zeros(3, 1) for v in esp) and M.hstack(*esp).rank() == 3
ex('4', 'Para el sistema $Ax=b$ con ' + math('A = ' + mat(A)) + ' y ' + math('b = ' + mat(b)) + ':\n\n**a)** reducí la matriz ampliada; **b)** indicá las variables pivote y las libres, y escribí la solución general como una solución particular más las soluciones especiales de $Ax=0$.',
   '**a)** ' + solve_system(A, b) + r'''

**b)** Las variables pivote son $x_1$ y $x_3$; las libres son $x_2$, $x_4$ y $x_5$.

- **Solución particular**, con las tres libres en cero: $(-1,0,1,0,0)$.
- **Soluciones especiales** de $Ax=0$, con una libre en 1 y las otras en 0:
  - con $x_2=1$: $(1,1,0,0,0)$
  - con $x_4=1$: $(2,0,-3,1,0)$
  - con $x_5=1$: $(4,0,-5,0,1)$

**Solución general:**

$x=(-1,0,1,0,0)+r(1,1,0,0,0)$

$\quad+\,s(2,0,-3,1,0)+t(4,0,-5,0,1)$''')

# =============================== SEGUNDO PARCIAL 2024 ===============================
examen('parciales/2024-segundo-parcial', 'Segundo parcial · 2024', 'Álgebra Lineal, primer cuatrimestre de 2024')
A = M([[1, -2, 3], [1, 1, 1]])
ex('1', r'Sea $S$ el conjunto de soluciones de $x-2y+3z=0$; $x+y+z=0$. Hallá una base de $S$ con componentes enteras y su dimensión, y decidí si $S$ es una recta, un plano o todo $\mathbb{R}^3$.',
   solve_system(A, [0, 0], 'xyz') + '\n\nCon $z=3$ salen números enteros: $(-5,2,3)$. **Base: {(−5, 2, 3)}. Dimensión 1: S es una recta** que pasa por el origen.')
assert A * M([-5, 2, 3]) == s.zeros(2, 1)
A = M([[1, 2], [2, 4]]); assert A**100 == 5**99 * A
ex('2', '**a)** Diagonalizá ' + math('A = ' + mat(A)) + '. **b)** Calculá $A^{100}$.',
   '**a)** ' + ep(A, 2) + '\n\nCon ' + math('P = ' + mat(matriz_p(A)[0])) + ' y ' + math('D = ' + mat(matriz_p(A)[1])) + ' vale $A=PDP^{-1}$.\n\n**b)** $A^{100}=PD^{100}P^{-1}$, y solo hay que elevar la diagonal:\n\n'
   + math('A^{100} = ' + mat(matriz_p(A)[0]) + r'\begin{bmatrix}0 & 0 \\ 0 & 5^{100}\end{bmatrix}' + mat(matriz_p(A)[0].inv()) + r' = 5^{99}' + mat(A)))
A = M([[1, -2, 3], [-3, 1, 2], [3, 2, -1]]); assert A * A.adjugate() == A.det() * s.eye(3)
ex('3', 'Calculá el determinante y la matriz adjunta de ' + math('A = ' + mat(A)) + '. Usalos para hallar $A^{-1}$.',
   '**Determinante.** ' + det(A) + '\n\n**Adjunta.** Calculamos los nueve cofactores (el menor de cada lugar, con signos alternados) y trasponemos la matriz que forman:\n\n' + math(r'\mathrm{Cof}(A) = ' + mat(A.cofactor_matrix())) + '\n\n' + math(r'\mathrm{Adj}(A) = ' + mat(A.adjugate()))
   + '\n\n**Inversa.** ' + math(r'A^{-1} = \frac{1}{\det A}\,\mathrm{Adj}(A) = ' + mat(A.inv())))
V = M([[1, 1, 1], [0, 1, 1], [1, 0, 1]]); W = M([[3, 3, 4], [-3, 1, -2]]); z = M([1, 8, -2]); co = V.inv() * z; assert V * co == z
ex('4', r'$T$ es una transformación lineal de $\mathbb{R}^3$ en $\mathbb{R}^2$ con $T(1,0,1)=(3,-3)$, $T(1,1,0)=(3,1)$ y $T(1,1,1)=(4,-2)$. Calculá $T(1,8,-2)$.',
   'Escribimos $(1,8,-2)=c_1(1,0,1)+c_2(1,1,0)+c_3(1,1,1)$. ' + solve_system(V, z, 'c') + '\n\nComo $T$ es lineal, se aplica con los mismos coeficientes:\n\n$T(1,8,-2)=' + ' '.join([f'{co[0]}(3,-3)', ('+' if co[1] >= 0 else '-') + f'{abs(co[1])}(3,1)', ('+' if co[2] >= 0 else '-') + f'{abs(co[2])}(4,-2)']) + '$\n\n**T(1, 8, −2) = ' + vec(W * co) + '.**')

# =============================== FINALES 2025 ===============================
def infinitas():
    A = M([[1, 5, -2], [2, 9, 1], [1, 6, k]])
    return ('Escalonamos: F₂ → F₂ − 2F₁ da $-y+5z=-3$, y F₃ → F₃ − F₁ da $y+(k+2)z=3$. Sumamos esas dos:\n\n$(k+7)z=0$\n\nSi $k\\neq -7$, entonces $z=0$ y la solución es única. Para tener infinitas soluciones tiene que ser **k = −7**.\n\nCon ese valor resolvemos. ' + solve_system(A.subs(k, -7), [1, -1, 4], 'xyz'))
k = s.Symbol('k')
AX = M([[0, 1, -1, 0], [1, 2, 1, 3], [0, 2, 0, x], [0, -4, x, -2]]); assert s.expand(AX.det() - (x**2 - 4 * x + 4) * (AX.det().subs(x, 0) / 4)) == 0
q_det = '**a)** Hallá los valores de $x$ para los que ' + math('A = ' + mat(AX)) + r' es inversible.' + '\n\n' + r'**b)** Calculá $\det(4B^{-1})$ si $B$ es de $5\times 5$ y $\det B=6$.'
def inversible():
    B = AX.minor_submatrix(1, 0); d = s.factor(AX.det()); assert s.expand(d + B.det()) == 0
    return ('**a)** Desarrollamos por la primera columna, que tiene un solo número distinto de cero (el 1 de la fila 2, con signo −):\n\n' + math(r'\det A = -' + mat(B, 'vmatrix') + ' = ' + s.latex(s.expand(d)) + ' = ' + s.latex(d))
            + '\n\nSe anula solo cuando $x=2$. **A es inversible para todo x ≠ 2.**\n\n**b)** El 4 sale una vez por cada una de las cinco filas: ' + math(r'\det(4B^{-1}) = 4^5 \cdot \frac{1}{\det B} = \frac{1024}{6} = \frac{512}{3}') + '.')
assert s.solve(AX.det(), x) == [2]
A25 = [(4, -1, 3), (2, 2, -1), (2, 7, -6)]
q25 = r'¿Forman una base de $\mathbb{R}^3$ los vectores $(4,-1,3)$, $(2,2,-1)$ y $(2,7,-6)$? Si no, hallá una base del subespacio que generan.'
def base25():
    c_ = M.hstack(*map(M, A25)).nullspace()[0]; e = enteros(c_); assert M.hstack(*map(M, A25)) * e == s.zeros(3, 1)
    return span(A25) + '\n\n**No forman una base de** $\\mathbb{R}^3$: hacen falta tres vectores independientes y acá hay solo dos. La relación entre ellos es ' + combinacion(e, [v_(i) for i in range(3)]) + ' = 0.'

examen('finales/2025-tema-i', 'Final integrador · 2025 · Tema I', 'Álgebra Lineal, 2025')
ex('1', 'Según el enunciado, las películas *Titanic*, *Ryan* y *Bastardos* suman 17 premios. *Ryan* ganó cinco veces lo que *Bastardos*, y *Titanic* ganó el doble que *Ryan* más uno. ¿Cuántos premios ganó cada una?',
   'Llamamos $x$, $y$, $z$ a los premios de *Titanic*, *Ryan* y *Bastardos*. Las condiciones son:\n\n$x-2y=1$; $y-5z=0$; $x+y+z=17$\n\n' + solve_system([[1, -2, 0], [0, 1, -5], [1, 1, 1]], [1, 0, 17], 'xyz') + '\n\n***Titanic* ganó 11; *Ryan*, 5; y *Bastardos*, 1.**')
q_k = 'Hallá $k$ para que el sistema $x+5y-2z=1$; $2x+9y+z=-1$; $x+6y+kz=4$ tenga infinitas soluciones, y resolvelo.'
ex('2', q_k, infinitas()); ex('3', q_det, inversible())
cand = [(-5, -1, -1), (0, 0, 0), (1, 0, -1)]; u = M([1, 1, -1]); v = M([1, -1, 2])
def prueba(w):
    d = M.hstack(u, v, M(w)).det()
    return math(mat(M.hstack(u, v, M(w)), 'vmatrix') + f' = {d}') + ('. **Sirve:** los tres son independientes.' if d else '. **No sirve:** quedan dependientes.')
ex('4', r'¿Con cuáles de estos vectores $w$ el conjunto $(1,1,-1)$, $(1,-1,2)$, $w$ es una base de $\mathbb{R}^3$?' + '\n\n' + incisos((f'$w={vtex(w)}$' for w in cand), 'a'), 'Tres vectores del espacio forman una base cuando el determinante que arman no es cero.\n\n' + incisos(map(prueba, cand), 'a'))

examen('finales/2025-tema-ii', 'Final integrador · 2025 · Tema II', 'Álgebra Lineal, 2025')
ex('1', 'Hallá $a$ para que $(-a,a,1,1)$ pertenezca al subespacio generado por $(1,2,1,1)$, $(1,0,1,-1)$ y $(1,0,1,0)$.',
   'En los tres generadores la primera coordenada es igual a la tercera, así que en cualquier combinación pasa lo mismo. Entonces $-a=1$, o sea $a=-1$.\n\nFalta ver que con ese valor el vector $(1,-1,1,1)$ realmente se obtiene. ' + combinations([(1, 2, 1, 1), (1, 0, 1, -1), (1, 0, 1, 0)], [(1, -1, 1, 1)]) + '\n\n**a = −1.**')
ex('2', q25, base25())
ex('3', '¿Verdadero o falso? Justificá.\n\n' + incisos([r'Los $(x,y,z,w)$ que cumplen $x+z=2$; $y+2w=5$ forman un subespacio de $\mathbb{R}^4$.', '$(1,1,1)$ pertenece al subespacio generado por $(2,8,2)$ y $(1,5,1)$.', 'La matriz ' + m([[1, 2, 3], [5, k, 3 * k], [3, 6, 9]]) + ' no es inversible para ningún $k$.'], 'a'),
   incisos(['**Falso.** El vector nulo no cumple $x+z=2$.', '**Verdadero.** $2(2,8,2)-3(1,5,1)=(4-3,\\ 16-15,\\ 4-3)=(1,1,1)$.', '**Verdadero.** La tercera fila es el triple de la primera, así que el determinante es 0 para todo $k$.'], 'a'))
A = M([[6, -3], [2, 1]])
q_diag = 'Diagonalizá ' + math('A = ' + mat(A)) + ' y calculá $A^{10}$.'
ex('4', q_diag, eigen(A, 10))

examen('finales/2025-tema-iii', 'Final integrador · 2025 · Tema III', 'Álgebra Lineal, 2025')
ex('1', q_k, infinitas()); ex('2', q_det, inversible()); ex('3', q25, base25())
ex('4', 'Hallá los autoespacios de ' + math('A = ' + mat(A)) + ', diagonalizala y calculá $A^{10}$.', eigen(A, 10))

# =============================== MATEMÁTICA II · 2023 ===============================
FU = 'Matemática II, 2023. Incluye congruencias e inducción, que no son temas de Álgebra Lineal'
examen('parciales/2023-tema-1', 'Matemática II · Primer parcial · 2023 · Tema 1', FU)
A = M([[0, 0, 1], [0, 1, 1], [1, 1, 1]])
ex('1', '**a)** Hallá por Gauss–Jordan la inversa de ' + math('A = ' + mat(A)) + '. **b)** Calculá su determinante desarrollando por la primera columna.',
   '**a)** ' + inv(A) + '\n\n**b)** En la primera columna solo hay un 1, en la fila 3, que lleva signo +: ' + math(r'\det A = 1 \cdot ' + mat([[0, 1], [1, 1]], 'vmatrix') + ' = -1') + '.')
ex('2', r'Para el sistema $2x+2y+\alpha z=1$; $2x+\alpha y+8z=3$: **a)** decidí para qué valores de $\alpha$ es incompatible, compatible indeterminado o compatible determinado; **b)** elegí un valor de cada caso posible, resolvelo y decí si el conjunto solución es un punto, una recta o un plano.',
   r'''**a)** Con F₂ → F₂ − F₁ la segunda ecuación queda $(\alpha-2)y+(8-\alpha)z=2$.

Los dos coeficientes no pueden ser cero a la vez, porque $\alpha$ no puede valer 2 y 8 al mismo tiempo. Entonces siempre hay dos pivotes, y como hay tres incógnitas queda una libre.

**El sistema es compatible indeterminado para todo α real.** Nunca es incompatible ni determinado.

**b)** Elegimos α = 2. ''' + solve_system([[2, 2, 2], [2, 2, 8]], [1, 3], 'xyz') + '\n\nHay una sola variable libre: **el conjunto solución es una recta**.')
def q3(cond, vals): return rf'Sea $A$ una matriz de $3\times 3$ en la que {cond}. **a)** Demostrá que ' + math('Ax = ' + mat(M(vals))) + ' no tiene solución. **b)** ¿Es inversible $A$?'
ex('3', q3('la fila 1 más la fila 2 da la fila 3', [1, 2, 4]),
   r'''**a)** Si sumamos las dos primeras ecuaciones, el lado izquierdo es igual al de la tercera. Entonces los términos independientes también tendrían que sumar: $1+2=4$. Es falso, así que **no hay solución**.

**b)** **No es inversible.** Si lo fuera, el sistema tendría solución para cualquier $b$. También se ve porque una fila es combinación de las otras y el determinante es 0.''')
ex('4', r'Resolvé $18x\equiv 30$ (mód 42) y expresá las soluciones módulo 42.', r'''El máximo común divisor de 18 y 42 es 6, y 6 divide a 30: hay 6 soluciones módulo 42.

Dividimos todo por 6: $3x\equiv 5$ (mód 7). Multiplicamos por 5, porque $3\cdot 5=15\equiv 1$ (mód 7): $x\equiv 25\equiv 4$ (mód 7).

Sumando 7 desde el 4 salen todas: **4, 11, 18, 25, 32 y 39** (mód 42).''')
assert [n for n in range(42) if (18 * n - 30) % 42 == 0] == [4, 11, 18, 25, 32, 39]
ex('5', r'Probá por inducción que $3^{2n+2}+2^{6n+1}$ es divisible por 11 para todo $n$ natural.', r'''Llamamos $S_n=3^{2n+2}+2^{6n+1}$.

**Base.** $S_0=9+2=11$. Si los naturales empiezan en 1: $S_1=81+128=209=11\cdot 19$.

**Paso inductivo.** Suponemos que $S_n$ es múltiplo de 11. Entonces:

$S_{n+1}=9\cdot 3^{2n+2}+64\cdot 2^{6n+1}=9S_n+55\cdot 2^{6n+1}$

Los dos términos son múltiplos de 11: el primero por hipótesis y el segundo porque $55=5\cdot 11$. **Vale para todo n.**''')

examen('parciales/2023-tema-2', 'Matemática II · Primer parcial · 2023 · Tema 2', FU)
A = M([[2, -1, 0], [-1, 2, -1], [0, -1, 2]])
ex('1', '**a)** Hallá por Gauss–Jordan la inversa de ' + math('A = ' + mat(A)) + '. **b)** Calculá su determinante.', '**a)** ' + inv(A) + '\n\n**b)** ' + det(A))
ex('2', r'Para el sistema $x-2y+4z=\alpha$; $2x+3y-z=\beta$; $3x+y+3z=\gamma$: **a)** decidí para qué ternas $(\alpha,\beta,\gamma)$ es incompatible, compatible indeterminado o compatible determinado; **b)** elegí una terna de cada caso posible, resolvelo y decí si el conjunto solución es un punto, una recta o un plano.',
   r'''**a)** El lado izquierdo de la tercera ecuación es la suma de los otros dos. Con F₃ → F₃ − F₁ − F₂ queda $0=\gamma-\alpha-\beta$.

- Si $\gamma\neq\alpha+\beta$: **incompatible**.
- Si $\gamma=\alpha+\beta$: quedan dos ecuaciones independientes para tres incógnitas, **compatible indeterminado**.
- **Nunca** es compatible determinado.

**b)** Elegimos $(1,2,3)$, que cumple $3=1+2$. ''' + solve_system([[1, -2, 4], [2, 3, -1], [3, 1, 3]], [1, 2, 3], 'xyz') + '\n\nHay una sola variable libre: **el conjunto solución es una recta**.')
ex('3', q3('la fila 1 menos la fila 2 da la fila 3', [3, 2, -1]), r'''**a)** Si a la primera ecuación le restamos la segunda, el lado izquierdo es igual al de la tercera. Entonces tendría que ser $3-2=-1$. Es falso, así que **no hay solución**.

**b)** **No es inversible:** una fila es combinación de las otras, y entonces el determinante es 0.''')
ex('4', r'Resolvé $6x\equiv 3$ (mód 21) y expresá las soluciones módulo 21.', r'''El máximo común divisor de 6 y 21 es 3, y 3 divide a 3: hay 3 soluciones módulo 21.

Dividimos todo por 3: $2x\equiv 1$ (mód 7). Multiplicamos por 4, porque $2\cdot 4=8\equiv 1$ (mód 7): $x\equiv 4$ (mód 7).

**Soluciones: 4, 11 y 18** (mód 21).''')
assert [n for n in range(21) if (6 * n - 3) % 21 == 0] == [4, 11, 18]
ex('5', r'Probá por inducción que $\sum_{k=0}^{n}(3+5k)=\frac{(n+1)(6+5n)}{2}$ para todo $n$ natural.', r'''**Base.** Con $n=0$: a la izquierda queda $3$ y a la derecha $\frac{1\cdot 6}{2}=3$.

**Paso inductivo.** Suponemos que vale para $n$. Para $n+1$ se suma un término más, $3+5(n+1)=8+5n$:

$\frac{(n+1)(6+5n)}{2}+8+5n=\frac{5n^2+21n+22}{2}=\frac{(n+2)(5n+11)}{2}$

Eso es la fórmula con $n+1$ en lugar de $n$, porque $6+5(n+1)=5n+11$. **Vale para todo n.**''')
n_ = s.Symbol('n'); assert s.expand((n_ + 1) * (6 + 5 * n_) + 16 + 10 * n_ - (n_ + 2) * (5 * n_ + 11)) == 0 and s.expand((n_ + 2) * (5 * n_ + 11)) == 5 * n_**2 + 21 * n_ + 22

examen('parciales/2023-segundo-cuatrimestre', 'Matemática II · Primer parcial · 2.º cuatrimestre de 2023', FU)
A = M([[0, 0, 0, 1], [0, 0, 2, 1], [0, 3, 1, 1], [4, 1, 1, 1]])
ex('1', '**a)** Hallá por Gauss–Jordan la inversa de ' + math('A = ' + mat(A)) + '. **b)** Calculá su determinante.', '**a)** ' + inv(A) + '\n\n**b)** ' + det(A))
ex('2', r'**a)** Hallá los pares $(\alpha,\beta)$ para los que los planos $x+2y+\alpha z=1$ y $2x+\alpha y+\beta z=3$ se cortan en una recta, y los pares para los que son paralelos. **b)** Elegí un par del primer caso y hallá dos puntos de la recta.',
   r'''**a)** Los planos son paralelos cuando sus normales son proporcionales: $(2,\alpha,\beta)=2(1,2,\alpha)$. De ahí sale $\alpha=4$ y $\beta=2\alpha=8$.

- **Paralelos** solo con $(\alpha,\beta)=(4,8)$. No coinciden, porque el doble de la primera ecuación daría 2 a la derecha y no 3.
- **Se cortan en una recta** con cualquier otro par.

**b)** Elegimos $\alpha=\beta=0$: queda $x+2y=1$; $2x=3$. Entonces $x=\frac{3}{2}$, $y=-\frac{1}{4}$ y $z$ es libre. Dos puntos son **(3/2, −1/4, 0)** y **(3/2, −1/4, 1)**.''')
ex('3', r'Sea $A$ de $3\times 3$ en la que la fila 1 menos el doble de la fila 2 da la fila 3. Demostrá que no existe $B$ de $3\times 2$ tal que ' + math('AB = ' + mat([[2, 4], [-1, 2], [5, 7]])) + '.',
   r'''Cada fila de $AB$ es la fila correspondiente de $A$ multiplicada por $B$. Por eso las filas de $AB$ cumplen la misma relación: fila 1 − 2 · fila 2 = fila 3.

Pero $(2,4)-2(-1,2)=(4,0)$, y la tercera fila es $(5,7)$. No coinciden, así que **esa B no existe**.''')
ex('4', r'Hallá el menor número natural $n$ tal que 26 divide a $20n-8$ y 29 divide a $17n-5$.', r'''**Primera condición:** $20n\equiv 8$ (mód 26). Dividimos por 2: $10n\equiv 4$ (mód 13). Multiplicamos por 4, porque $10\cdot 4=40\equiv 1$ (mód 13): $n\equiv 16\equiv 3$ (mód 13).

**Segunda condición:** $17n\equiv 5$ (mód 29). Multiplicamos por 12, porque $17\cdot 12=204\equiv 1$ (mód 29): $n\equiv 60\equiv 2$ (mód 29).

**Las dos juntas:** escribimos $n=3+13t$ y reemplazamos: $13t\equiv -1\equiv 28$ (mód 29). Multiplicamos por 9, porque $13\cdot 9=117\equiv 1$ (mód 29): $t\equiv 252\equiv 20$ (mód 29). Entonces $n=3+13\cdot 20$.

**n = 263.** Control: $20\cdot 263-8=5252=26\cdot 202$ y $17\cdot 263-5=4466=29\cdot 154$.''')
assert next(n for n in range(1, 400) if (20 * n - 8) % 26 == 0 and (17 * n - 5) % 29 == 0) == 263 and 252 % 29 == 20
ex('5', r'Probá por inducción que 7 divide a $3^{2n+2}-2^{n+1}$ para todo $n$ natural.', r'''Llamamos $S_n=3^{2n+2}-2^{n+1}$.

**Base.** $S_0=9-2=7$. Si los naturales empiezan en 1: $S_1=81-4=77=7\cdot 11$.

**Paso inductivo.** Suponemos que $S_n$ es múltiplo de 7. Entonces:

$S_{n+1}=9\cdot 3^{2n+2}-2\cdot 2^{n+1}=9S_n+7\cdot 2^{n+1}$

Los dos términos son múltiplos de 7. **Vale para todo n.**''')

# =============================== FINAL Y SEGUNDO PARCIAL 2026 ===============================
examen('finales/2026-1c', 'Final integrador · Primer cuatrimestre de 2026', 'Álgebra Lineal, primer cuatrimestre de 2026')
P = M([1, 1, 1]); q1 = M([3, -2, 1]) - P; q2 = M([-1, -6, -3]) - P; n = q1.cross(q2); assert n.dot(P) == n.dot(M([3, -2, 1])) == n.dot(M([-1, -6, -3])); v = M([-6, 4, -2])
nn, dd = normalizar(n, n.dot(P))
ex('1', r'El plano $\pi$ pasa por $(1,1,1)$, $(3,-2,1)$ y $(-1,-6,-3)$. La recta $L$ es $X=(3,-2,1)+t(-6,4,-2)$. **a)** ¿Son subespacios de $\mathbb{R}^3$? **b)** Hallá la intersección.',
   f'**Ecuación del plano.** Dos vectores del plano son ${vtex(q1)}$ y ${vtex(q2)}$. Su producto vectorial es ' + math(vtex(n)) + '. ' + plane(P, n) + '\n\n**a)** Una recta o un plano son subespacios cuando pasan por el origen.\n\n- El plano: al reemplazar $(0,0,0)$ '
   + (f'queda $0={dd}$. ' if dd != 0 else 'la ecuación se cumple. ') + ('**No es subespacio.**' if dd != 0 else '**Es subespacio.**') + r' ' + '\n- La recta: con $t=\\frac{1}{2}$ da $(3-3,\\ -2+2,\\ 1-1)=(0,0,0)$. **Es subespacio.**\n\n**b)** ' + line_plane([3, -2, 1], v, nn, dd) + ('' if nn.dot(v) == 0 else ' Es el punto que ya se veía en los datos: $(3,-2,1)$ está en el plano y en la recta.' if s.Rational(dd - nn.dot(M([3, -2, 1]))) == 0 else ''))
ex('2', '**a)** Mostrá que $v_1=(1,2,3,4)$, $v_2=(0,1,0,-1)$ y $v_3=(1,3,3,3)$ son linealmente dependientes. **b)** Escribí cada uno como combinación de los otros dos. **c)** Hallá una base del subespacio que generan.',
   '**a)** $v_1+v_2=(1,3,3,3)=v_3$, entonces $v_1+v_2-v_3=0$ con coeficientes que no son todos cero. **Son dependientes.**\n\n**b)** $v_3=v_1+v_2$; $v_1=v_3-v_2$; $v_2=v_3-v_1$.\n\n**c)** $v_3$ sobra, y $v_1$ y $v_2$ no son proporcionales. **Base: {(1, 2, 3, 4), (0, 1, 0, −1)}. Dimensión 2.**')
A = M([[1, 1, 1], [2, 2, 2], [1, -1, 1]])
ex('3', r'$(3,1,-1)$ es solución del sistema $\alpha x+y+z=3$; $2x+\beta y+2z=6$; $x-y+\gamma z=1$. **a)** Hallá $\alpha$, $\beta$ y $\gamma$. **b)** Calculá el determinante de la matriz de coeficientes. **c)** Hallá todas las soluciones y mostrá tres.',
   '**a)** Reemplazamos la solución en cada ecuación:\n\n- $3\\alpha+1-1=3$, entonces $\\alpha=1$.\n- $6+\\beta-2=6$, entonces $\\beta=2$.\n- $3-1-\\gamma=1$, entonces $\\gamma=1$.\n\n**b)** La segunda fila, $(2,2,2)$, es el doble de la primera. **El determinante es 0.**\n\n**c)** ' + solve_system(A, [3, 6, 1], 'xyz') + '\n\nTres soluciones: **(3, 1, −1)**, **(2, 1, 0)** y **(1, 1, 1)**.')
for w in [(3, 1, -1), (2, 1, 0), (1, 1, 1)]: assert A * M(w) == M([3, 6, 1])
A = M([[1, 2], [3, 4]]); X_, Y_, Z_, W_ = s.symbols('x y z w'); B = M([[X_, Y_], [Z_, W_]]); C = B.subs({Z_: 3 * Y_ / 2, W_: X_ + 3 * Y_ / 2}); assert (A * C - C * A).applyfunc(s.expand) == s.zeros(2)
ex('4', 'Sea ' + math('A = ' + mat(A)) + r' y sea $S$ el conjunto de las matrices $B$ de $2\times 2$ tales que $AB=BA$.' + '\n\n' + incisos(['Mostrá tres elementos de $S$.', 'Probá que $S$ es un subespacio.', 'Hallá la forma general de las matrices de $S$ y mostrá otros tres elementos.'], 'a'),
   incisos(['La matriz nula, la identidad y la propia $A$ conmutan con $A$.',
            'La nula está en $S$. Si $AB=BA$ y $AC=CA$, entonces $A(B+C)=AB+AC=BA+CA=(B+C)A$. Y si $r$ es un número, $A(rB)=r(AB)=r(BA)=(rB)A$. La suma y los múltiplos quedan en $S$: **es un subespacio**.',
            'Escribimos ' + math('B = ' + mat(B)) + ' y calculamos:\n\n' + math('AB - BA = ' + mat((A * B - B * A).applyfunc(s.expand))) + '\n\nIgualamos a cero. De la primera entrada, $z=\\frac{3}{2}y$. De la segunda, $w=x+\\frac{3}{2}y$. Con eso las otras dos también se anulan. **Forma general:**\n\n' + math('B = ' + mat(C)) + ', con $x$ e $y$ libres.\n\nPor ejemplo, con $(x,y)$ igual a $(2,0)$, $(0,2)$ y $(1,-2)$:\n\n' + ', '.join(m(C.subs({X_: p, Y_: q})) for p, q in [(2, 0), (0, 2), (1, -2)]) + '.'], 'a'))

examen('parciales/2026-segundo-parcial', 'Segundo parcial · Primer cuatrimestre de 2026', 'Álgebra Lineal, primer cuatrimestre de 2026')
P = M([Q(5, 6), -1, Q(14, 3)]); v = M([Q(1, 2), -Q(3, 5), Q(14, 5)]); assert P - Q(5, 3) * v == s.zeros(3, 1)
ex('1', f'La recta $L$ es ' + math(f'X = {vtex(P)} + t\\,{vtex(v)}') + r' y el plano $\pi$ pasa por $(1,1,-1)$ con normal $(3,-2,1)$. **a)** ¿Son subespacios de $\mathbb{R}^3$? **b)** Hallá la intersección.',
   r'''**a)** Son subespacios si pasan por el origen.

- La recta: con $t=-\frac{5}{3}$ las tres coordenadas dan cero. **Es subespacio.**
- El plano: su ecuación es $3x-2y+z=3-2-1=0$, que el origen cumple. **Es subespacio.**

**b)** ''' + line_plane(P, v, [3, -2, 1], 0) + ' Es decir, solo tienen en común el origen.')
vs = [(1, -1, 5), (2, 3, 1), (-1, -9, 13)]; n = enteros(M(vs[0]).cross(M(vs[1]))); assert all(n.dot(M(w)) == 0 for w in vs)
ec = lineal(n, s.symbols('x y z'))
ex('2', 'Sea $S$ el subespacio generado por $(1,-1,5)$, $(2,3,1)$ y $(-1,-9,13)$. **a)** Hallá su dimensión y una ecuación que lo describa. **b)** ¿Pertenecen a $S$ los vectores $u=(2,4,-1)$ y $w=(1,1,3)$?',
   '**a)** ' + span(vs) + f'\n\nEs un plano por el origen. Una normal es el producto vectorial de los dos vectores de la base, que es proporcional a ${vtex(n)}$. **Ecuación:** ${ec}=0$.\n\n**b)** Reemplazamos en la ecuación:\n\n'
   + '\n'.join(f'- ${nom}$ da ${n.dot(M(w))}$: **{"pertenece" if n.dot(M(w)) == 0 else "no pertenece"}**.' for nom, w in [('u', (2, 4, -1)), ('w', (1, 1, 3))]))
g = [[[2, -1], [4, 0]], [[0, -3], [1, 5]], [[4, 1], [7, -5]]]; assert 2 * M(g[0]) - M(g[1]) == M(g[2])
ex('3', '¿Son linealmente independientes las matrices ' + ', '.join(math(f'{c} = ' + mat(z)) for c, z in zip('ABC', g)) + '? Si no lo son, escribí una como combinación de las otras.',
   'Leemos cada matriz por filas y la ponemos como columna. Llamamos v₁, v₂, v₃ a $A$, $B$ y $C$.\n\n' + independence([[sum(z, []) for z in g]], False) + '\n\nDespejando: **C = 2A − B**.')
A = M([[1, 2, -1], [4, 1, al], [-2, al, 2]]); assert s.expand(A.det() + (al + 4)**2) == 0 and A.subs(al, -4).rank() == 2
ex('4', r'Sea $S$ el subespacio generado por $(1,4,-2)$, $(2,1,\alpha)$ y $(-1,\alpha,2)$. ¿Para qué valores de $\alpha$ tiene dimensión 1, 2 o 3? Hallá una base en cada caso posible.',
   'Ponemos los vectores como columnas y calculamos el determinante:\n\n' + math(mat(A, 'vmatrix') + r' = -\alpha^2 - 8\alpha - 16 = -(\alpha + 4)^2') + r'''

- **Dimensión 3** si $\alpha\neq -4$: el determinante no es cero y los tres vectores forman una base.
- **Dimensión 2** si $\alpha=-4$: el determinante es cero, pero los dos primeros vectores no son proporcionales. Una base es $(1,4,-2)$, $(2,1,-4)$.
- **Dimensión 1: nunca**, porque los dos primeros vectores no son proporcionales para ningún $\alpha$.''')
ex('5', '¿Verdadero o falso? Justificá.\n\n' + incisos([r'$\mathbb{R}^2$ sin el punto $(1,2)$ es un subespacio de $\mathbb{R}^2$.', 'Si a un conjunto linealmente dependiente se le agrega un vector, sigue siendo dependiente.', r'Tres vectores linealmente independientes de $\mathbb{R}^3$ forman una base.', r'Las soluciones de una ecuación lineal homogénea no nula con 100 incógnitas forman un subespacio de dimensión 99.'], 'a'),
   incisos(['**Falso.** $(-1,-2)$ está en el conjunto, pero al multiplicarlo por $-1$ da $(1,2)$, que no está.', '**Verdadero.** La misma combinación que daba cero sigue dando cero si al vector nuevo se le pone coeficiente 0.', '**Verdadero.** El espacio tiene dimensión 3, así que tres vectores independientes ya lo generan.', '**Verdadero.** Una ecuación no nula da rango 1, y la dimensión es $100-1=99$.'], 'a'))
