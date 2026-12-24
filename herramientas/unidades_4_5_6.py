"""Contenido de las unidades 4, 5 y 6."""
from paginas import unidad, sec, ex, incisos, letras, matrices
from ayudas import *

# =============================== UNIDAD 4 ===============================
unidad(4, 'Vectores, rectas y planos', '4.1 a 4.26')
sec('Lo que hay que saber', r'''- **Módulo (norma):** $\|v\|=\sqrt{v\cdot v}$. Un vector es unitario si su módulo es 1.
- **Producto escalar:** $u\cdot v=u_1v_1+u_2v_2+\dots$ Da un número. Dos vectores no nulos son **ortogonales** si $u\cdot v=0$ y **paralelos** si uno es múltiplo del otro.
- **Producto vectorial** (en el espacio): $u\times v$ es un vector ortogonal a los dos.
- **Recta:** un punto $P$ y una dirección $v$. Vectorial: $X=P+t\,v$. En el plano también se escribe con una ecuación implícita $ax+by=c$, donde $(a,b)$ es ortogonal a la recta.
- **Plano:** un punto $P$ y un vector normal $n$ (ortogonal al plano): $n\cdot(X-P)=0$, que queda como $ax+by+cz=d$ con $n=(a,b,c)$.

**Error típico:** en el espacio, dos rectas que no se cortan no son necesariamente paralelas. Si las direcciones no son proporcionales, son **alabeadas**.''')
sec('Problemas básicos')
ex('4.1', r'Dados $u=(2,3)$, $v=(4,-1)$ y $w=(-3,2)$: **1)** dibujalos desde el origen; **2)** calculá $u+v$ y comprobalo con la regla del paralelogramo; **3)** calculá $2u-w$.',
   r'''**1)** y **2)** $u+v=(2+4,\ 3-1)$ = **(6, 2)**. En el dibujo, es la diagonal del paralelogramo de lados $u$ y $v$.

![Los tres vectores y el paralelogramo de lados u y v](img/4-1-vectores.png)

**3)** $2u-w=(4,6)-(-3,2)$ = **(7, 4)**.''')
ex('4.2', 'Calculá el módulo de cada vector.\n\n' + incisos(['$(-4,4)$', r'$(1,\sqrt{3})$', '$(6,-8)$']), incisos([r'$\sqrt{16+16}=\sqrt{32}=4\sqrt{2}$', r'$\sqrt{1+3}=2$', r'$\sqrt{36+64}=10$']))
assert (4 * M([-2, 5]) - 3 * M([2, -8])).norm() == 2 * s.sqrt(533)
ex('4.3', r'Dados $a=(-2,5)$ y $b=(2,-8)$, calculá:' + '\n\n' + incisos([r'$\frac{2}{5}a$', '$3(a+b)$', r'$\|4a-3b\|$']),
   incisos([r'$\left(-\frac{4}{5},\ 2\right)$', r'$3\,(0,-3)=(0,-9)$', r'$4a-3b=(-8,20)-(6,-24)=(-14,44)$. Su módulo es $\sqrt{196+1936}=\sqrt{2132}=2\sqrt{533}\approx 46{,}2$.']))
ex('4.4', r'Mostrá que $v=\left(\frac{3}{5},\frac{4}{5}\right)$ es unitario.', r'$\|v\|=\sqrt{\frac{9}{25}+\frac{16}{25}}=\sqrt{\frac{25}{25}}=1$. **Es unitario.**')
ex('4.5', 'Decidí si los vectores de cada par son ortogonales, paralelos o ninguna de las dos cosas, y dibujalos.\n\n' + incisos(['$u=(3,5)$ y $v=(-6,-10)$', '$u=(-2,9)$ y $v=(6,10)$', '$u=(7,0)$ y $v=(0,-23)$']),
   incisos(['$v=-2u$: son **paralelos**, con sentidos opuestos.', r'$u\cdot v=-12+90=78\neq 0$, así que no son ortogonales. Tampoco son proporcionales: $\frac{6}{-2}\neq\frac{10}{9}$. **Ninguna de las dos cosas.**', r'$u\cdot v=0$: son **ortogonales**.'])
   + '\n\n![Los tres pares de vectores](img/4-5-pares.png)')
ex('4.6', 'Decidí si el punto $P$ pertenece a la recta.\n\n' + incisos([r'$X=(3,5)+t(1,-2)$ y $P=(1,1)$', r'$X=(3,-2)+t(1,1)$ y $P=\left(\frac{5}{2},-\frac{5}{2}\right)$', '$2x+y=3$ y $P=(0,3)$', '$4x-3y=-2$ y $P=(1,-2)$', '$x=4+5t$, $y=3-2t$ y $P=(-6,7)$', '$x=-8+2t$, $y=11-3t$ y $P=(-1,2)$']),
   'Con parámetro: buscamos el $t$ que da la primera coordenada y vemos si también da la segunda. Con ecuación implícita: reemplazamos.\n\n' + incisos([
    '$3+t=1$ da $t=-2$. Entonces $y=5+4=9$, que no es 1. **No pertenece.**', r'$3+t=\frac{5}{2}$ da $t=-\frac{1}{2}$. Entonces $y=-2-\frac{1}{2}=-\frac{5}{2}$. **Pertenece.**', r'$2\cdot 0+3=3$. **Pertenece.**',
    r'$4\cdot 1-3\cdot(-2)=10\neq -2$. **No pertenece.**', '$4+5t=-6$ da $t=-2$. Entonces $y=3+4=7$. **Pertenece.**', r'$-8+2t=-1$ da $t=\frac{7}{2}$. Entonces $y=11-\frac{21}{2}=\frac{1}{2}$, que no es 2. **No pertenece.**']))
line7 = [((0, 0), (2, -1)), ((0, -2), (2, 1)), ((1, -2), (2, 1)), ((1, -1), (2, 3)), ((2, -3), (1, 0)), ((2, -3), (-1, 2)), ((5, 0), (0, 1)), ((3, 2), (7, 5)), ((2, -1), (1, 0)), ((2, -1), (3, 1)), ((3, 1), (0, 1)), ((0, 0), (3, 2)), ((-2, 3), (4, 1))]
por7 = ['', '', '', 'La dirección es $Q-P=(2,3)$. ', 'La dirección es $Q-P=(1,0)$: es horizontal. ', 'La dirección es $B-A=(-2,4)$; usamos la mitad, $(-1,2)$. ', 'Es vertical, con dirección $(0,1)$. ', 'La normal es $(5,-7)$, entonces una dirección es $(7,5)$. Un punto es $(3,2)$, porque $15-14=1$. ',
        'La recta $y=3$ es horizontal, con dirección $(1,0)$. ', 'La normal es $(-1,3)$, entonces una dirección es $(3,1)$. ', 'La dirección es $B-A=(0,1)$: es vertical. ', 'Una dirección ortogonal a $(-2,3)$ es $(3,2)$. ', 'Una dirección ortogonal a $(1,-4)$ es $(4,1)$. ']
ex('4.7', 'Escribí las ecuaciones vectorial, paramétricas e implícita de cada recta del plano.\n\n' + incisos([
    'Pasa por el origen con dirección $(2,-1)$.', 'Pasa por $(0,-2)$ y es paralela a $(2,1)$.', 'Pasa por $(1,-2)$ con dirección $(2,1)$.', 'Pasa por $P=(1,-1)$ y $Q=(3,2)$.', 'Pasa por $P=(2,-3)$ y $Q=(3,-3)$.', 'Pasa por $A=(2,-3)$ y $B=(0,1)$.', 'Todos sus puntos tienen abscisa 5.', 'Tiene ecuación implícita $5x-7y=1$.',
    'Es paralela a $y=3$ y pasa por $(2,-1)$.', 'Es paralela a $-x+3y=2$ y pasa por $(2,-1)$.', 'Tiene la dirección del vector que va de $A=(1,-2)$ a $B=(1,-1)$ y pasa por $(3,1)$.', 'Pasa por el origen y es ortogonal a $(-2,3)$.', 'Pasa por $(-2,3)$ y es ortogonal a $(1,-4)$.']),
   'La implícita sale de tomar una normal ortogonal a la dirección: si la dirección es $(p,q)$, sirve $(q,-p)$.\n\n' + incisos(t + line(P, v) for t, (P, v) in zip(por7, line7)))
pairs = [((-7, 3, 1), (2, 0, 4)), ((-1, -1, -1), (2, 0, 2))]
ex('4.8', 'Hallá en cada caso un vector ortogonal a los dos.\n\n' + incisos(f'$u={vtex(u)}$ y $v={vtex(v)}$' for u, v in pairs),
   'El producto vectorial $u\\times v=(u_2v_3-u_3v_2,\\ u_3v_1-u_1v_3,\\ u_1v_2-u_2v_1)$ siempre sirve.\n\n' + incisos([
    r'$u\times v=(12,\ 30,\ -6)$. Control: $u\cdot(12,30,-6)=-84+90-6=0$ y $v\cdot(12,30,-6)=24-24=0$.', r'$u\times v=(-2,\ 0,\ 2)$. Control: $u\cdot(-2,0,2)=2-2=0$ y $v\cdot(-2,0,2)=-4+4=0$.']))
for (u, v), r in zip(pairs, [(12, 30, -6), (-2, 0, 2)]): assert M(u).cross(M(v)) == M(r)
ex('4.9', r'''**1)** Escribí una ecuación vectorial de la recta que cumple:

**a)** tiene dirección $(2,-1,3)$ y pasa por $(1,2,-1)$; **b)** es paralela a $X=(1,5,7)+t(2,3,-4)$ y pasa por el origen; **c)** pasa por $(1,5,1)$ y $(-4,2,3)$.

**2)** ¿Pertenecen $P=(1,1,1)$ y $Q=(5,0,5)$ a la recta del inciso 1a?

**3)** Mostrá dos puntos de la recta del inciso 1b.''',
   '**1a)** ' + line((1, 2, -1), (2, -1, 3)) + '\n\n**1b)** Usamos la misma dirección. ' + line((0, 0, 0), (2, 3, -4)) + '\n\n**1c)** La dirección es la resta de los puntos, $(-5,-3,2)$. ' + line((1, 5, 1), (-5, -3, 2)) + r'''

**2)** Para $P$: $1+2t=1$ da $t=0$, pero entonces $y=2$ y no 1. **P no pertenece.** Para $Q$: $1+2t=5$ da $t=2$, y con ese valor $y=0$ y $z=5$. **Q pertenece.**

**3)** Con $t=0$ sale **(0, 0, 0)** y con $t=1$ sale **(2, 3, −4)**.''')
ex('4.10', r'''**1)** Escribí una ecuación del plano que cumple:

**a)** pasa por $(1,2,-1)$ y es perpendicular a $(-1,2,3)$; **b)** es paralelo a $x+y+1=0$ y pasa por $(1,1,-1)$; **c)** pasa por $(2,-1,0)$ y es perpendicular a la recta $X=t(1,0,-1)$.

**2)** Escribí también una ecuación vectorial de cada uno.

**3)** Mostrá dos puntos del plano 1a.

**4)** ¿Pertenecen el origen y $(1,1,1)$ al plano 1a?''',
   '**1)** y **2)** Con la normal y el punto sale la ecuación. Para la vectorial usamos dos vectores ortogonales a la normal que no sean paralelos.\n\n**a)** ' + plane((1, 2, -1), (-1, 2, 3)) + '\n\n**b)** Los planos paralelos comparten la normal, $(1,1,0)$. ' + plane((1, 1, -1), (1, 1, 0)) + '\n\n**c)** La dirección de la recta, $(1,0,-1)$, es la normal del plano. ' + plane((2, -1, 0), (1, 0, -1)) + r'''

**3)** Por ejemplo, **(1, 2, −1)** y **(2, 1, 0)**.

**4)** El origen cumple la ecuación: **pertenece**. Con $(1,1,1)$ queda $1-2-3=-4\neq 0$: **no pertenece**.''')
assert M([-1, 2, 3]).dot(M([2, 1, 0])) == 0
triples = [((-2, 1, 1), (0, 2, 3), (1, 0, -1)), ((3, 2, 1), (2, 1, -1), (-1, 3, 2))]
def tri(P, R, S):
    P, R, S = M(P), M(R), M(S); u, v = R - P, S - P; n = u.cross(v); assert n.dot(P) == n.dot(R) == n.dot(S)
    return f'$Q-P={vtex(u)}$ y $R-P={vtex(v)}$. La normal es ' + math(rf'{vtex(u)} \times {vtex(v)} = {vtex(n)}') + '. ' + plane(P, n)
ex('4.11', 'Hallá una ecuación del plano que pasa por los tres puntos.\n\n' + incisos(f'$P={vtex(P)}$, $Q={vtex(R)}$ y $R={vtex(S)}$' for P, R, S in triples),
   'Con los tres puntos armamos dos vectores del plano. Su producto vectorial es una normal.\n\n' + incisos(tri(*t) for t in triples))
ex('4.12', 'Hallá las ecuaciones vectorial y paramétricas de la recta donde se cortan los planos.\n\n' + incisos(['$-2x+3y+7z+2=0$ y $x+2y-3z+5=0$', '$3x-5y+2z=0$ y $z=0$']),
   '**1)** ' + solve_system([[-2, 3, 7], [1, 2, -3]], [-2, -5], 'xyz') + '\n\nEsa es la recta. Para que la dirección quede sin fracciones tomamos $z=7t$. ' + line((-Q(11, 7), -Q(12, 7), 0), (23, -1, 7)) + '\n\n**2)** Con $z=0$ queda $3x=5y$. Una solución es $x=5$, $y=3$. ' + line((0, 0, 0), (5, 3, 0)))
sec('Problemas avanzados')
ex('4.13', r'$a$ y $b$ son vectores; $\alpha$ y $\beta$ son números. ¿Cada expresión es un vector o un escalar (un número)?' + '\n\n' + incisos(['$-a$', r'$\|a\|$', '$a+b$', r'$a\cdot b$', r'$\alpha(a\cdot b)$', r'$\alpha a$', r'$\alpha\beta$', r'$\|a+b\|$', r'$a\cdot(a+b)$', r'$\frac{1}{\beta}a$, con $\beta\neq 0$']),
   r'''**Vectores: 1, 3, 6 y 10.** Sumar vectores o multiplicarlos por un número da otro vector.

**Escalares: 2, 4, 5, 7, 8 y 9.** El módulo y el producto escalar dan números, y las operaciones entre números también.''')
ex('4.14', r'Dados $u=(5,-4)$, $v=(4,1)$ y $w=(1,2)$, hallá los números $\lambda$ y $\beta$ para que $u=\lambda v+\beta w$.', r'Igualando coordenadas queda el sistema $4\lambda+\beta=5$; $\lambda+2\beta=-4$. Llamamos $c_1=\lambda$ y $c_2=\beta$. ' + solve_system([[4, 1], [1, 2]], [5, -4], 'c') + '\n\nEntonces **λ = 2 y β = −3**.')
ex('4.15', 'Hallá $x$ si $3a-5b+2x=0$, con $a=(-3,1)$ y $b=(-2,5)$.', r'Despejamos: $x=\frac{1}{2}(5b-3a)=\frac{1}{2}\left((-10,25)-(-9,3)\right)=\frac{1}{2}(-1,22)$. **x = (−1/2, 11).**')
ex('4.16', r'Hallá los valores de $t$ para que $(t,\ t+1)$ tenga módulo $\sqrt{5}$.', r'Elevamos al cuadrado: $t^2+(t+1)^2=5$, o sea $2t^2+2t-4=0$. Dividimos por 2 y factorizamos: $(t+2)(t-1)=0$. **t = −2 o t = 1.**' + '\n\nLos vectores son $(-2,-1)$ y $(1,2)$, los dos de módulo $\\sqrt{5}$.')
ex('4.17', 'Hallá el vector de módulo 4 que tiene la misma dirección y el mismo sentido que $a=(-6,8)$.', r'Dividimos $a$ por su módulo para hacerlo unitario y multiplicamos por 4. Como $\|a\|=\sqrt{36+64}=10$:' + '\n\n' + r'$\frac{4}{10}(-6,8)$ = **(−12/5, 16/5)**')
ex('4.18', r'Dados $u=(-3,6)$ y $v=(2,\alpha)$, hallá $\alpha$ para que sean: **1)** ortogonales; **2)** paralelos.', incisos([r'$u\cdot v=-6+6\alpha=0$. **α = 1.**', r'Tiene que ser $v=c\,u$. De la primera coordenada, $-3c=2$ da $c=-\frac{2}{3}$. Entonces $\alpha=6\cdot\left(-\frac{2}{3}\right)$. **α = −4.**']))
ex('4.19', r'Dados $u=(1,\alpha)$ y $v=(2,\beta)$, hallá $\alpha$ y $\beta$ para que sean: **1)** ortogonales; **2)** paralelos.', incisos([r'$u\cdot v=2+\alpha\beta=0$. Sirven todos los pares con **αβ = −2**, por ejemplo $\alpha=1$ y $\beta=-2$.', r'La primera coordenada obliga a que $v=2u$. Sirven todos los pares con **β = 2α**, con $\alpha$ cualquiera.']))
lines21 = [((2, 1), (3, 2), (1, 2), (1, -1)), ((0, 2), (4, 2), (1, 6), (1, -3)), ((0, 4), (1, 0), (1, 2), (1, 1)), ((4, 0), (2, 1), (4, 0), (2, 1)), ((0, 5), (1, -3), (1, 1), (-1, 3))]
pre = ['L₁ pasa por $(2,1)$ con dirección $(3,2)$, porque su normal es $(2,-3)$. ', 'L₁ tiene dirección $B-A=(4,2)$. La dirección de L₂ es ortogonal a $(3,1)$, por ejemplo $(1,-3)$. ', 'L₁ es horizontal: pasa por $(0,4)$ con dirección $(1,0)$. ', 'L₁ pasa por $(4,0)$ con dirección $(2,1)$, porque su normal es $(1,-2)$. ', 'L₁ pasa por $(0,5)$ con dirección $(1,-3)$, porque su normal es $(3,1)$. ']
en21 = ['L₁: $2x-3y=1$; L₂: $X=(1,2)+t(1,-1)$', 'L₁ pasa por $A=(0,2)$ y $B=(4,4)$; L₂ pasa por $(1,6)$ y su dirección es ortogonal a $(3,1)$', 'L₁ tiene todos los puntos de ordenada 4; L₂ pasa por $(1,2)$ y es paralela a $(1,1)$', 'L₁: $x-2y=4$; L₂: $X=(4,0)+k(2,1)$', 'L₁: $3x+y=5$; L₂ pasa por $(1,1)$ y es paralela a $(-1,3)$']
sol21 = [p + line_inter(*l) for p, l in zip(pre, lines21)]
ex('4.20', 'Hallá la intersección de L₁ y L₂.\n\n' + incisos(en21[:3]), 'Escribimos las dos en forma vectorial, con parámetro $t$ en L₁ y $u$ en L₂, e igualamos.\n\n' + incisos(sol21[:3]) + '\n\nLos dibujos están en el ejercicio 4.21.')
ex('4.21', 'Hallá la intersección de L₁ y L₂ y decí qué significa geométricamente.\n\n' + incisos(en21),
   'Los tres primeros incisos son los del 4.20: rectas que se cortan en un punto.\n\n' + incisos(sol21) + '\n\n![Las cinco situaciones del ejercicio: tres pares que se cortan, uno que coincide y uno paralelo](img/4-21-rectas.png)')
ex('4.22', 'Mostrá que no existen $c_1$, $c_2$ y $c_3$ tales que $c_1(1,2,-3)+c_2(5,7,1)+c_3(6,9,-2)=(4,5,0)$.', 'Cada coordenada da una ecuación. ' + solve_system([[1, 5, 6], [2, 7, 9], [-3, 1, -2]], [4, 5, 0], 'c') + ' Por eso esos números no existen.')
ex('4.23', 'Hallá todos los $c_1$, $c_2$ y $c_3$ tales que $c_1(2,7,8)+c_2(1,-1,3)+c_3(3,6,11)=(0,0,0)$.', 'Cada coordenada da una ecuación. ' + solve_system([[2, 1, 3], [7, -1, 6], [8, 3, 11]], [0, 0, 0], 'c') + '\n\nPor ejemplo, con $c_3=-1$ quedan $c_1=c_2=1$: el tercer vector es la suma de los otros dos.')
uu = M(s.symbols('u1:4', real=True)); vv = M(s.symbols('v1:4', real=True))
assert s.expand(uu.cross(vv).dot(uu.cross(vv)) - uu.dot(uu) * vv.dot(vv) + uu.dot(vv)**2) == 0
ex('4.24', 'Demostrá:\n\n' + incisos([r'$\|u+v\|^2+\|u-v\|^2=2\|u\|^2+2\|v\|^2$', r'$u\cdot v=\frac{1}{4}\|u+v\|^2-\frac{1}{4}\|u-v\|^2$', r'$\|u\times v\|^2=\|u\|^2\|v\|^2-(u\cdot v)^2$, en el espacio']),
   r'''Para 1 y 2 usamos que $\|w\|^2=w\cdot w$ y desarrollamos:

$\|u+v\|^2=\|u\|^2+2\,u\cdot v+\|v\|^2$

$\|u-v\|^2=\|u\|^2-2\,u\cdot v+\|v\|^2$

**1)** Sumamos las dos: los términos $2\,u\cdot v$ se cancelan y queda $2\|u\|^2+2\|v\|^2$.

**2)** Las restamos: queda $4\,u\cdot v$. Dividiendo por 4 sale la igualdad.

**3)** Escribimos los dos lados con coordenadas. A la izquierda:

$(u_2v_3-u_3v_2)^2+(u_3v_1-u_1v_3)^2+(u_1v_2-u_2v_1)^2$

Al desarrollar aparecen los seis cuadrados $u_i^2v_j^2$ con $i\neq j$, menos $2u_iv_iu_jv_j$ para cada par $i<j$.

A la derecha, $(u_1^2+u_2^2+u_3^2)(v_1^2+v_2^2+v_3^2)$ da los nueve cuadrados $u_i^2v_j^2$. Al restar $(u_1v_1+u_2v_2+u_3v_3)^2$ se van los tres con $i=j$ y quedan restando los mismos dobles productos. **Los dos lados son iguales.**''')
assert M([-1, 4, 7]).dot(M([6, -7, 3]).cross(M([4, 0, 1]))) == 227
ex('4.25', r'''**1)** Demostrá que $u\cdot(v\times w)$ es el determinante de la matriz que tiene a $u$, $v$ y $w$ como filas.

**2)** Usalo para calcularlo con $u=(-1,4,7)$, $v=(6,-7,3)$ y $w=(4,0,1)$.''',
   r'''**1)** Desarrollamos el determinante por la primera fila:

$u_1(v_2w_3-v_3w_2)-u_2(v_1w_3-v_3w_1)+u_3(v_1w_2-v_2w_1)$

Los paréntesis, con su signo, son las tres coordenadas de $v\times w$. Entonces esa suma es $u\cdot(v\times w)$.

**2)** ''' + det([[-1, 4, 7], [6, -7, 3], [4, 0, 1]]))
l2 = [((2, 1), (3, 2), (0, 9), (1, -4)), ((5, 0), (2, 1), (2, -1), (2, 1)), ((0, -3), (1, 2), (0, -3), (1, 2))]
l3 = [((2, 1, 3), (1, 2, -1), (2, 1, 3), (-1, 3, 1)), ((1, -3, 0), (2, -1, 4), (2, 5, -1), (-4, 2, -8)), ((3, 0, 1), (-1, 2, 4), (2, 2, 5), (1, -2, -4)), ((1, 0, 2), (1, -1, 3), (0, 2, 1), (2, 1, 0))]
P = M([1, 0, 3]); n = (M([2, -1, 1]) - P).cross(M([0, 2, 4]) - P); assert (list(n), n.dot(P)) == ([3, 1, 1], 6)
n3 = M([1, 2, 0]).cross(M([0, 3, 1])); assert (list(n3), n3.dot(M([2, 0, 0]))) == ([2, -1, 3], 4)
lp = [((1, -1, 0), (1, 2, 3), (2, -1, 1), 5), ((2, 1, 0), (3, -1, 2), (1, 5, 1), 4), ((2, 0, -1), (2, 1, -3), (1, -5, -1), 3)]
def bloque(t, items): return f'**{t}**\n\n' + incisos(items)
def rec(P, v, p): return f'$X={vtex(P)}+{p}{vtex(v)}$'
ex('4.26', 'Hallá las intersecciones e interpretalas geométricamente.\n\n' + bloque('A. Dos rectas en el plano', ['L₁: $2x-3y=1$; L₂: $y=-4x+9$', 'L₁: $3x-6y=15$; L₂: $x=2+2t$, $y=-1+t$', 'L₁: $y=2x-3$; L₂: $-4x+2y+6=0$'])
   + '\n\n' + bloque('B. Dos rectas en el espacio', [f'L₁: {rec(P, v, "t")}; L₂: {rec(R, w, "u")}' for P, v, R, w in l3])
   + '\n\n' + bloque('C. Dos planos', ['π₁ pasa por $(1,-1,2)$ con normal $(2,3,-1)$; π₂: $x-2y+4z-5=0$', 'π₁ pasa por $(1,0,3)$, $(2,-1,1)$ y $(0,2,4)$; π₂: $4x+6y-2z=12$', 'π₁: $2x-y+3z-4=0$; π₂: $X=(2,0,0)+u(1,2,0)+v(0,3,1)$'])
   + '\n\n' + bloque('D. Una recta y un plano', [f'{rec(P, v, "t")}; plano ${implicita(n, b)}$' for P, v, n, b in lp])
   + '\n\n' + bloque('E. Tres planos', ['$x-2y+z=3$; $2x-4y+2z=6$; $-x+2y-z=-3$', '$2x+y-3z=4$; $4x+2y-6z=12$; $-2x-y+3z=5$', '$x+3y-z=2$; $2x+6y-2z=4$; $3x-y+2z=5$', '$x-y+z=2$; $2x+y-z=1$; $x+2y+2z=9$', '$x+y+z=1$; $2x+2y+2z=4$; $-3x-3y-3z=9$']),
   '#### A. Dos rectas en el plano\n\n' + incisos(p + line_inter(*l) for p, l in zip(
       ['L₁ pasa por $(2,1)$ con dirección $(3,2)$; L₂ pasa por $(0,9)$ con dirección $(1,-4)$. ', 'L₁ pasa por $(5,0)$ con dirección $(2,1)$; L₂ pasa por $(2,-1)$ con dirección $(2,1)$. ', 'Las dos se pueden escribir como $2x-y=3$. '], l2))
   + '\n\n#### B. Dos rectas en el espacio\n\n' + incisos(line_inter(*l) for l in l3)
   + '\n\n#### C. Dos planos\n\n**1)** La ecuación de π₁ es $2x+3y-z=-3$. ' + solve_system([[2, 3, -1], [1, -2, 4]], [-3, 5], 'xyz') + '\n\nHay una sola variable libre: **los planos se cortan en una recta**.'
   + '\n\n**2)** Con dos vectores de π₁, $(1,-1,-2)\\times(-1,2,1)=(3,1,1)$, y la ecuación es $3x+y+z=6$. ' + solve_system([[3, 1, 1], [4, 6, -2]], [6, 12], 'xyz') + '\n\n**Los planos se cortan en una recta.**'
   + '\n\n**3)** La normal de π₂ es $(1,2,0)\\times(0,3,1)=(2,-1,3)$ y su ecuación es $2x-y+3z=4$, la misma que la de π₁. **Son el mismo plano**: la intersección es todo el plano.'
   + '\n\n#### D. Una recta y un plano\n\n' + incisos(line_plane(*l) for l in lp)
   + '\n\n#### E. Tres planos\n\n**1)** La segunda ecuación es el doble de la primera y la tercera es su opuesta. **Los tres son el mismo plano** y la intersección es todo el plano.'
   + '\n\n**2)** Las normales son proporcionales. Dividiendo por 2 la segunda y por −1 la tercera, quedan $2x+y-3z$ igual a 4, a 6 y a −5. **Son tres planos paralelos distintos**: no hay intersección.'
   + '\n\n**3)** La segunda ecuación es el doble de la primera: son el mismo plano, y el tercero no es paralelo. ' + solve_system([[1, 3, -1], [2, 6, -2], [3, -1, 2]], [2, 4, 5], 'xyz') + '\n\n**La intersección es una recta.**'
   + '\n\n**4)** ' + solve_system([[1, -1, 1], [2, 1, -1], [1, 2, 2]], [2, 1, 9], 'xyz') + '\n\n**Los tres planos se cortan en el punto (1, 3/2, 5/2).**'
   + '\n\n**5)** Simplificando, quedan $x+y+z$ igual a 1, a 2 y a −3. **Son tres planos paralelos distintos**: no hay intersección.'
   + '\n\n![Posiciones de los tres planos: el mismo plano, tres paralelos, una recta en común y un punto en común](img/4-26-planos.png)')

# =============================== UNIDAD 5 ===============================
unidad(5, 'Espacios vectoriales', '5.1 a 5.39')
sec('Lo que hay que saber', r'''- **Subespacio:** contiene al vector nulo, y al sumar dos de sus vectores o multiplicar uno por un número el resultado sigue adentro. **Control rápido:** si no contiene al cero, no es subespacio.
- **Combinación lineal** de $v_1,\dots,v_k$: un vector de la forma $c_1v_1+\dots+c_kv_k$. El conjunto de todas ellas es el subespacio **generado** por esos vectores.
- **Linealmente independientes (LI):** la única combinación que da el vector nulo es la que tiene todos los coeficientes iguales a cero. Si hay otra, son **linealmente dependientes (LD)**.
- **Base:** conjunto LI que genera el espacio. La **dimensión** es la cantidad de vectores de una base.

**Cómo decidirlo:** ponemos los vectores como columnas y reducimos por filas. Si hay un pivote por columna, son LI. Los vectores **originales** de las columnas con pivote forman una base de lo que generan.

Para las soluciones de $Ax=0$: dimensión = cantidad de incógnitas − rango.''')
sec('Espacios y subespacios')
u = M([2, 0, -1, 3]); v = M([5, 4, 7, -1]); w = M([6, 2, 0, 9])
ops = [('u-v', u - v), ('7v+3w', 7 * v + 3 * w), ('-w+v', -w + v), ('3(u-7v)', 3 * (u - 7 * v)), ('-3v-8w', -3 * v - 8 * w), ('2v-(u+w)', 2 * v - (u + w))]
ex('5.1', 'Dados $u=(2,0,-1,3)$, $v=(5,4,7,-1)$ y $w=(6,2,0,9)$, calculá:\n\n' + incisos((f'${o}$' for o, _ in ops), 'a'), incisos((f'${o}={vtex(z)}$' for o, z in ops), 'a'))
ex('5.2', 'Con los vectores del 5.1, hallá $x$ si $2u-v+x=7x+w$.', f'Pasamos las $x$ al mismo lado: $6x=2u-v-w={vtex(2*u-v-w)}$. Dividimos por 6: **x = {vec((2*u-v-w)/6)}**.')
ex('5.3', 'Hallá $c_1,c_2,c_3,c_4$ tales que $c_1(-1,3,2,0)+c_2(2,0,4,-1)+c_3(7,1,1,4)+c_4(6,3,1,2)=(0,5,6,-3)$.', 'Cada coordenada da una ecuación. ' + solve_system(M.hstack(*map(M, [(-1, 3, 2, 0), (2, 0, 4, -1), (7, 1, 1, 4), (6, 3, 1, 2)])), [0, 5, 6, -3], 'c'))
ex('5.4', 'Mostrá que no existen $c_1,c_2,c_3$ tales que $c_1(1,0,-2,1)+c_2(2,0,1,2)+c_3(1,-2,2,3)=(1,0,1,0)$.', 'Cada coordenada da una ecuación. ' + solve_system(M.hstack(*map(M, [(1, 0, -2, 1), (2, 0, 1, 2), (1, -2, 2, 3)])), [1, 0, 1, 0], 'c'))
m2 = lambda t: math(r'\begin{bmatrix}' + t + r'\end{bmatrix}')
ex('5.5', '¿Cuáles de estos conjuntos son espacios vectoriales? Si alguno no lo es, decí qué propiedad falla.\n\n' + incisos([
    r'Las ternas de números reales, con la suma usual y el producto $\alpha(x,y,z)=(\alpha x,y,z)$.', r'Los pares $(x,y)$ con $x\geq 0$ y las operaciones usuales.', r'Las $n$-uplas de la forma $(x,x,\dots,x)$ con las operaciones usuales.',
    r'Los pares, con la suma $(x,y)+(x^\prime,y^\prime)=(x+x^\prime+1,\ y+y^\prime+1)$ y el producto usual.', 'Las matrices ' + m2(r'a & 1 \\ 1 & b') + ' con las operaciones usuales.', 'Las matrices ' + m2(r'a & 0 \\ 0 & b') + ' con las operaciones usuales.', 'Las matrices ' + m2(r'a & a+b \\ a+b & b') + ' con las operaciones usuales.']),
   incisos([r'**No.** Falla la distributividad respecto de la suma de números: $(1+1)(0,1,0)=(0,1,0)$, pero $1(0,1,0)+1(0,1,0)=(0,2,0)$.', '**No.** Faltan los opuestos: $(1,0)$ está en el conjunto, pero $-(1,0)=(-1,0)$ no.',
            r'**Sí.** La suma de dos de esas $n$-uplas y el producto por un número vuelven a tener todas las coordenadas iguales, y la nula está. Es la recta generada por $(1,1,\dots,1)$.',
            r'**No.** Falla la distributividad: $2\left((0,0)+(0,0)\right)=2(1,1)=(2,2)$, pero $2(0,0)+2(0,0)=(0,0)+(0,0)=(1,1)$.', '**No.** La suma no queda adentro: al sumar dos de estas matrices, los unos pasan a ser doses. Tampoco está la matriz nula.',
            '**Sí.** La suma de matrices diagonales y sus múltiplos son diagonales, y la nula también lo es.', '**Sí.** Todas se escriben como ' + math(r'a' + mat([[1, 1], [1, 0]]) + r' + b' + mat([[0, 1], [1, 1]])) + ', así que son el subespacio generado por esas dos matrices.']))
ex('5.6', r'¿Cuáles de estos conjuntos son subespacios de $\mathbb{R}^3$?' + '\n\n' + incisos(['Los vectores $(a,0,0)$.', 'Los vectores $(a,1,1)$.', 'Los vectores $(a,b,c)$ con $b=a+c$.', 'Los vectores $(a,b,c)$ con $b=a+c+1$.']),
   incisos(['**Sí:** es la recta generada por $(1,0,0)$.', '**No:** no contiene al vector nulo.', '**Sí:** son las soluciones de la ecuación homogénea $a-b+c=0$. Es el plano generado por $(1,1,0)$ y $(0,1,1)$.', '**No:** con $a=b=c=0$ quedaría $0=1$, así que no contiene al vector nulo.']))
ex('5.7', r'¿Cuáles de estos conjuntos son subespacios de las matrices de $2\times 2$?' + '\n\n' + incisos(['Las que tienen todas sus entradas enteras.', 'Las que cumplen $a+d=0$, siendo $a$ y $d$ los elementos de la diagonal.', 'Las que tienen determinante cero.']),
   incisos([r'**No:** al multiplicar por $\frac{1}{2}$ una matriz con un 1, aparece una entrada que no es entera.', '**Sí:** la nula cumple la condición. Si $a+d=0$ y $a^\\prime+d^\\prime=0$, la suma también da cero, y al multiplicar por un número sigue dando cero.',
            '**No:** ' + math(mat([[1, 0], [0, 0]]) + ' + ' + mat([[0, 0], [0, 1]]) + ' = ' + mat([[1, 0], [0, 1]])) + '. Las dos primeras tienen determinante 0 y la suma tiene determinante 1.']))
ex('5.8', '¿Cuáles de estos vectores son combinación lineal de $(1,-1,3)$ y $(2,4,0)$?\n\n' + incisos(['$(3,3,3)$', '$(4,2,6)$', '$(1,5,6)$', '$(0,0,0)$']), 'Buscamos $c_1$ y $c_2$ tales que $c_1(1,-1,3)+c_2(2,4,0)$ dé el vector pedido.\n\n' + combinations([(1, -1, 3), (2, 4, 0)], [(3, 3, 3), (4, 2, 6), (1, 5, 6)]) + '\n\n**4)** Sí: el vector nulo es siempre combinación lineal, con todos los coeficientes iguales a cero.')
ex('5.9', 'Escribí cada vector como combinación lineal de $(2,1,4)$, $(1,-1,3)$ y $(3,2,5)$.\n\n' + incisos(['$(5,9,5)$', '$(2,0,6)$', '$(0,0,0)$', '$(2,2,3)$'], 'a'),
   letras(combinations([(2, 1, 4), (1, -1, 3), (3, 2, 5)], [(5, 9, 5), (2, 0, 6), (0, 0, 0), (2, 2, 3)])))
obj = [[[6, 3], [0, 8]], [[-1, 7], [5, 1]], [[0, 0], [0, 0]], [[6, -1], [-8, -8]]]
ex('5.10', '¿Cuáles de las matrices de abajo son combinación lineal de ' + math('A = ' + mat([[1, 2], [-1, 3]])) + ', ' + math('B = ' + mat([[0, 1], [2, 4]])) + ' y ' + math('C = ' + mat([[4, -2], [0, -2]])) + '?\n\n' + matrices(obj, 'a'),
   'Cada entrada de la matriz da una ecuación. Las leemos por filas: por ejemplo, $A$ pasa a ser la columna $1,2,-1,3$.\n\n' + letras(combinations([(1, 2, -1, 3), (0, 1, 2, 4), (4, -2, 0, -2)], [sum(o, []) for o in obj], ['A', 'B', 'C'])))
sec('Independencia lineal')
ex('5.11', 'Explicá sin hacer cuentas por qué son linealmente dependientes:\n\n' + incisos(['$(1,2)$ y $(-3,-6)$', '$(1,2)$, $(5,2)$ y $(0,5)$', m([[1, 3], [2, 0]]) + ' y ' + m([[-1, -3], [-2, 0]])]),
   incisos([r'El segundo es $-3$ por el primero.', 'Son tres vectores en un espacio de dimensión 2: como mucho dos pueden ser independientes.', 'La segunda matriz es la opuesta de la primera.']))
z12 = [[(2, -1, 4), (3, 6, 2), (2, 10, -4)], [(3, 1, 1), (2, -1, 5), (4, 0, -3)], [(6, 0, -1), (1, 1, 4)], [(1, 3, 3), (0, 1, 4), (5, 6, 3), (7, 2, -1)]]
z13 = [[(1, 2, 1, -2), (0, -2, -2, 0), (0, 2, 3, 1), (3, 0, -3, 6)], [(4, -4, 8, 0), (2, 2, 4, 0), (6, 0, 0, 2), (6, 3, -3, 0)], [(4, 4, 0, 0), (0, 0, 6, 6), (-5, 0, 5, 5)], [(3, 0, 4, 1), (6, 2, -1, 2), (-3, 7, 8, 3)]]
def qv(items, e='1'): return incisos((', '.join(f'${vtex(x)}$' for x in vs) for vs in items), e)
COL = 'Ponemos los vectores como columnas y reducimos. Son LI cuando hay un pivote por columna.\n\n'
ex('5.12', r'¿Cuáles de estos conjuntos de $\mathbb{R}^3$ son linealmente dependientes?' + '\n\n' + qv(z12), COL + independence(z12) + '\n\n**Solo el cuarto es dependiente.** Se podía anticipar: son cuatro vectores en dimensión 3.')
ex('5.13', r'¿Cuáles de estos conjuntos de $\mathbb{R}^4$ son linealmente dependientes?' + '\n\n' + qv(z13), COL + independence(z13) + '\n\n**Ninguno es dependiente.**')
mb = [[[4, -2], [0, 1]], [[-2, 1], [0, 1]], [[0, 0], [0, -2]]]; mc = [[[1, 2, 0], [3, 0, 0]], [[2, 0, 0], [4, 0, 0]], [[0, 1, 0], [0, 0, 0]]]
z14 = [z12[1], [sum(x, []) for x in mb], [sum(x, []) for x in mc], [(1, 1), (2, 2)]]
ex('5.14', 'Decidí si cada conjunto es LI o LD.\n\n' + incisos([', '.join(f'${vtex(x)}$' for x in z12[1]), ', '.join(map(m, mb)), ', '.join(map(m, mc)), '$(1,1)$, $(2,2)$']),
   'Ponemos cada vector como columna. A las matrices las leemos por filas, y llamamos v₁, v₂, v₃ a los elementos en el orden dado.\n\n' + independence(z14))
def rgo(vs): return M.hstack(*map(M, vs)).rank()
def mismo(items, dim, si, no):
    out = []
    for vs in items:
        A = M.hstack(*map(M, vs)); r = rgo(vs)
        out.append(m(A) + ' → ' + m(A.rref()[0]) + f'. El rango es {r}: ' + (si if r <= dim else no))
    return incisos(out)
z15 = [[(1, 0, -2), (3, 1, 2), (1, -1, 0)], [(2, -1, 4), (4, 2, 3), (2, 7, -6)]]; z16 = [[(3, -6, 9), (2, -4, 6), (1, 1, 1)], [(2, -1, 4), (4, 2, 3), (2, 7, 6)], [(4, 6, 8), (2, 3, 4), (-2, -3, -4)]]
ex('5.15', '¿Están los tres vectores en un mismo **plano** que pasa por el origen?\n\n' + qv(z15), 'Están en un mismo plano si el subespacio que generan tiene dimensión 2 o menos.\n\n' + mismo(z15, 2, '**sí**, están en un mismo plano.', '**no**, generan todo el espacio.')
   + '\n\nEn el segundo, la reducida muestra que el tercer vector es $-3$ por el primero más 2 por el segundo.')
assert -3 * M([2, -1, 4]) + 2 * M([4, 2, 3]) == M([2, 7, -6])
ex('5.16', '¿Están los tres vectores en una misma **recta** que pasa por el origen?\n\n' + qv(z16), 'Están en una misma recta si todos son múltiplos de uno, es decir, si el rango es 1.\n\n' + mismo(z16, 1, '**sí**, están en una misma recta.', '**no**.')
   + '\n\nEn el primero, los dos primeros vectores son proporcionales, pero $(1,1,1)$ no.')
al = s.Symbol('alpha'); h = Q(1, 2); A = M([[al, -h, -h], [-h, al, -h], [-h, h, al]]); assert s.expand(A.det() - (al**3 - al / 4)) == 0
ex('5.17', r'¿Para qué valores de $\alpha$ son linealmente dependientes $u=\left(\alpha,-\frac{1}{2},-\frac{1}{2}\right)$, $v=\left(-\frac{1}{2},\alpha,\frac{1}{2}\right)$ y $w=\left(-\frac{1}{2},-\frac{1}{2},\alpha\right)$?',
   'Tres vectores del espacio son dependientes cuando el determinante que forman es cero.\n\n' + math(mat(A, 'vmatrix') + r' = \alpha^3 - \frac{\alpha}{4} = \alpha\left(\alpha^2 - \frac{1}{4}\right)') + r'''

Se anula para **α = 0, α = 1/2 y α = −1/2**.''')
ex('5.18', '¿Pertenece $(2,14,-3,7)$ al subespacio generado por $(1,4,-5,2)$ y $(1,2,3,1)$?', 'Buscamos si es combinación lineal de los generadores. ' + combinations([(1, 4, -5, 2), (1, 2, 3, 1)], [(2, 14, -3, 7)]) + ' **No pertenece.**')
ex('5.19', r'Hallá los valores de $\alpha$ para que $(3,\alpha-3,2\alpha)$ pertenezca al subespacio generado por $(2,0,4)$ y $(1,0,2)$.',
   r'''El primer generador es el doble del segundo, así que el subespacio es la recta formada por los múltiplos $c(1,0,2)=(c,0,2c)$.

Igualamos: $c=3$; $\alpha-3=0$; $2\alpha=2c=6$. Las dos últimas dan lo mismo: **α = 3**.''')
sec('Base y dimensión')
ex('5.20', 'Explicá sin hacer cuentas por qué no son bases del espacio indicado.\n\n' + incisos([r'$(1,2)$, $(0,3)$, $(2,7)$ para $\mathbb{R}^2$', r'$(-1,3,2)$, $(6,1,1)$ para $\mathbb{R}^3$', '$1+x+x^2$, $x-1$ para los polinomios de grado 2 o menos',
    ', '.join(map(m, [[[1, 1], [2, 3]], [[6, 0], [-1, 4]], [[3, 0], [1, 7]], [[5, 1], [4, 2]], [[7, 1], [2, 9]]])) + r' para las matrices de $2\times 2$'], 'a'),
   'Todas las bases de un espacio tienen la misma cantidad de vectores: su dimensión.\n\n' + incisos(['La dimensión es 2 y hay **3 vectores**: sobran, son dependientes.', 'La dimensión es 3 y hay **2 vectores**: faltan, no generan todo.', 'La dimensión es 3 (una base es $1,x,x^2$) y hay **2 polinomios**: faltan.', 'La dimensión es 4 y hay **5 matrices**: sobran.'], 'a'))
z21 = [[(2, 1), (3, 0)], [(4, 1), (-7, -8)], [(0, 0), (1, 3)], [(3, 9), (-4, -12)]]; z22 = [[(1, 0, 0), (2, 2, 0), (3, 3, 3)], [(3, 1, -4), (2, 5, 6), (1, 4, 8)], [(2, -3, 1), (4, 1, 1), (0, -7, 1)], [(1, 6, 4), (2, 4, -1), (-1, 2, 5)]]
def bases(items):
    out = []
    for vs in items:
        d = M.hstack(*map(M, vs)).det()
        out.append(math(mat(M.hstack(*map(M, vs)), 'vmatrix') + f' = {d}') + ('. **Es base.**' if d else '. **No es base.**'))
    return incisos(out, 'a')
for num, z, d in [('5.21', z21, 2), ('5.22', z22, 3)]:
    ex(num, rf'¿Cuáles de estos conjuntos son bases de $\mathbb{{R}}^{d}$?' + '\n\n' + qv(z, 'a'), f'Hay {d} vectores en dimensión {d}, así que alcanza con ver si son independientes. Lo son cuando el determinante no es cero.\n\n' + bases(z))
z23 = [[[3, 6], [3, -6]], [[0, -1], [-1, 0]], [[0, -8], [-12, -4]], [[1, 0], [-1, 2]]]
ex('5.23', 'Mostrá que estas matrices forman una base de las matrices de $2\\times 2$.\n\n' + ', '.join(map(m, z23)), 'Leemos cada matriz por filas y la ponemos como columna.\n\n' + independence([[sum(x, []) for x in z23]], False) + ' El espacio tiene dimensión 4 y son cuatro matrices independientes: **forman una base**.')
hom5 = [[[1, 1, -1], [-2, -1, 2], [-1, 0, 1]], [[3, 1, 1, 1], [5, -1, 1, -1]], [[1, -4, 3, -1], [2, -8, 6, -2]], [[1, -3, 1], [2, -6, 2], [3, -9, 3]], [[2, 1, 3], [1, 0, 5], [0, 1, 1]], [[1, 1, 1], [3, 2, -2], [4, 3, -1], [6, 5, 1]]]
for i, A in enumerate(hom5): ex(f'5.{24+i}', 'Hallá la dimensión y una base del espacio de soluciones de\n\n' + eqs(A, [0] * len(A), 'xyz' if i == 5 else 'x'), 'Reducimos la matriz de coeficientes:\n\n' + nullbasis(A))
ex('5.30', r'Hallá una base de cada subespacio de $\mathbb{R}^3$.' + '\n\n' + incisos(['El plano $3x-2y+5z=0$.', 'El plano $x-y=0$.', 'La recta $x=2t$, $y=-t$, $z=4t$.', 'Los vectores $(a,b,c)$ con $b=a+c$.'], 'a'),
   incisos([r'Despejamos $x=\frac{2}{3}y-\frac{5}{3}z$. Con $y=3$, $z=0$ sale $(2,3,0)$, y con $y=0$, $z=3$ sale $(-5,0,3)$. **Base: {(2, 3, 0), (−5, 0, 3)}.**', 'Es $x=y$, con $y$ y $z$ libres. **Base: {(1, 1, 0), (0, 0, 1)}.**', 'Todos los puntos son $t(2,-1,4)$. **Base: {(2, −1, 4)}.**', 'Son $(a,a+c,c)=a(1,1,0)+c(0,1,1)$. **Base: {(1, 1, 0), (0, 1, 1)}.**'], 'a'))
ex('5.31', r'Hallá la dimensión de cada subespacio de $\mathbb{R}^4$.' + '\n\n' + incisos(['Los vectores $(a,b,c,0)$.', 'Los vectores $(a,b,c,d)$ con $d=a+b$ y $c=a-b$.', 'Los vectores $(a,b,c,d)$ con $a=b=c=d$.'], 'a'),
   'La dimensión es la cantidad de letras que se pueden elegir libremente.\n\n' + incisos(['$a$, $b$ y $c$ son libres. **Dimensión 3.** Base: $(1,0,0,0)$, $(0,1,0,0)$, $(0,0,1,0)$.', 'Son $(a,b,a-b,a+b)=a(1,0,1,1)+b(0,1,-1,1)$. **Dimensión 2.**', 'Son $a(1,1,1,1)$. **Dimensión 1.**'], 'a'))
ex('5.32', r'Si $\{v_1,v_2,v_3\}$ es una base de $V$, demostrá que también lo es $\{u_1,u_2,u_3\}$, con $u_1=v_1$, $u_2=v_1+v_2$ y $u_3=v_1+v_2+v_3$.',
   r'''$V$ tiene dimensión 3, así que alcanza con ver que los tres nuevos son independientes. Supongamos que $c_1u_1+c_2u_2+c_3u_3=0$. Reemplazamos y agrupamos:

$(c_1+c_2+c_3)v_1+(c_2+c_3)v_2+c_3v_3=0$

Como los $v_i$ son independientes, los tres coeficientes son cero: $c_3=0$, después $c_2=0$ y después $c_1=0$. **Los $u_i$ son independientes y forman una base.**'''.replace('**Los $u_i$ son independientes y forman una base.**', 'Entonces los tres vectores nuevos son independientes y **forman una base**.'))
rc33 = [[[1, -3], [2, -6]], [[1, 2, -1], [2, 4, 6], [0, 0, -8]], [[1, 1, 2, 1], [1, 0, 1, 2], [2, 1, 3, 4]], [[1, -3, 2, 2, 1], [0, 3, 6, 0, -2], [2, -3, -2, 4, 4], [3, -3, 6, 6, 3], [5, -3, 10, 10, 5]]]
rc35 = [[[2, 0, 2, 2], [3, -4, -1, -9], [1, 2, 3, 7], [-3, 1, -2, 0]], [[2, 3, 5, 7, 4], [-1, 2, 1, 0, -2], [4, 1, 5, 9, 8]]]
rc37 = [[[1, -2, -4, 3], [-3, 6, 12, -9], [1, 0, 1, 3]], [[2, -4, 6, 8], [2, -1, 3, -5], [4, -5, 9, 3], [0, 1, -1, -2]]]
ex('5.33', 'Hallá, para cada matriz, una base del espacio de filas, una del espacio de columnas y el rango.\n\n' + matrices(rc33), incisos(row_col(A) for A in rc33))
z34 = [[(1, 1, -4, -3), (2, 0, 2, -2), (2, -1, 3, 2)], [(-1, 1, -2, 0), (3, 3, 6, 0), (9, 0, 0, 3)], [(1, 1, 0, 0), (0, 0, 1, 1), (-2, 0, 2, 2), (0, -3, 0, 3)]]
ex('5.34', 'Hallá una base del subespacio generado por estos vectores.\n\n' + qv(z34, 'a'), incisos((span(vs) for vs in z34), 'a') + '\n\nEn los tres casos los vectores dados ya eran independientes, por eso quedan todos.')
ex('5.35', 'Comprobá que el espacio de filas y el de columnas tienen la misma dimensión.\n\n' + matrices(rc35, 'a'), incisos((row_col(A) for A in rc35), 'a') + '\n\nEn los dos casos hay dos vectores en cada base: **las dimensiones coinciden** y son iguales al rango.')
def quitar(vs):
    A = M.hstack(*map(M, vs)); piv = A.rref()[1]; B = M.hstack(*[A[:, i] for i in piv]); fuera = []
    for i in range(A.cols):
        if i not in piv:
            c = B.gauss_jordan_solve(A[:, i])[0]; assert B * c == A[:, i]; fuera.append(f'{v_(i)} = ' + combinacion(c, [v_(j) for j in piv]))
    return span(vs) + '\n\nLos que quedaron afuera se leen en las columnas sin pivote de la reducida: ' + ' y '.join(f'**{f}**' for f in fuera) + '.'
z36 = [[(1, -1, 5, 2), (-2, 3, 1, 0), (4, -5, 9, 4), (0, 4, 2, -3), (-7, 18, 2, -8)], [(1, 0, 1, 1), (-3, 3, 7, 1), (-1, 3, 9, 3), (-5, 3, 5, -1)]]
ex('5.36', 'Elegí entre estos vectores una base del subespacio que generan y escribí los demás como combinación lineal de ella. Los llamamos v₁, v₂, … en el orden dado.\n\n' + qv(z36), incisos(map(quitar, z36)))
ex('5.37', 'Hallá una base del espacio de filas y una del espacio de columnas.\n\n' + matrices(rc37, 'a'), incisos((row_col(A) for A in rc37), 'a') + '\n\nSi se pidieran bases formadas por filas de la propia matriz, en a) sirven las filas 1 y 3, y en b) las filas 1, 2 y 4.')
assert M([rc37[0][0], rc37[0][2]]).rank() == 2 and M([rc37[1][i] for i in (0, 1, 3)]).rank() == 3
z38 = [([[1, 3], [4, -6]], [-2, 10]), ([[1, -4], [2, -8]], [0, 1]), ([[1, -1, 1], [1, 1, -1], [-1, -1, 1]], [2, 0, 0])]
ex('5.38', 'Decidí si $b$ está en el espacio de columnas de $A$. Si está, escribilo como combinación lineal de las columnas.\n\n' + incisos((math('A = ' + mat(A)) + ' y ' + math('b = ' + mat(b)) for A, b in z38), 'a'),
   'Hay que ver si $Ax=b$ tiene solución: los valores de $x$ son los coeficientes de las columnas.\n\n**a)** ' + solve_system(*z38[0]) + '\n\n**Sí:** $b$ es la primera columna menos la segunda.\n\n**b)** ' + solve_system(*z38[1]) + ' **No está.**\n\n**c)** ' + solve_system(*z38[2]) + '\n\n**Sí.** Con $x_3=0$ queda $x_1=1$ y $x_2=-1$: $b$ es la primera columna menos la segunda.')
ex('5.39', r'Demostrá:' + '\n\n' + incisos([r'Si $A$ es de $3\times 5$, sus columnas son linealmente dependientes.', r'Si $A$ es de $5\times 3$, sus filas son linealmente dependientes.'], 'a'),
   incisos([r'Las columnas son 5 vectores de $\mathbb{R}^3$. Al ponerlas en una matriz hay 3 filas, así que hay como mucho 3 pivotes. Quedan al menos 2 columnas sin pivote, y por eso son dependientes.', r'Las filas de $A$ son las columnas de $A^T$, que es de $3\times 5$. Por el inciso anterior son dependientes.'], 'a'))

# =============================== UNIDAD 6 ===============================
unidad(6, 'Autovalores, autovectores y diagonalización', '6.1 a 6.30')
sec('Lo que hay que saber', r'''- $\lambda$ es **autovalor** de $A$ si existe un vector $v\neq 0$ tal que $Av=\lambda v$. Ese $v$ es un **autovector**. En la guía aparecen como *eigenvalor* y *eigenvector*.
- **Para hallar los autovalores** se resuelve la ecuación característica $\det(\lambda I-A)=0$.
- **Para hallar los autovectores** se resuelve $(A-\lambda I)v=0$ con cada autovalor. Las soluciones forman el **autoespacio**.
- **Multiplicidad algebraica:** cuántas veces se repite la raíz. **Multiplicidad geométrica:** la dimensión del autoespacio. La geométrica nunca supera a la algebraica.
- $A$ de $n\times n$ es **diagonalizable** si hay $n$ autovectores independientes, es decir, si las dimensiones de los autoespacios suman $n$. Entonces $P^{-1}AP=D$: las columnas de $P$ son los autovectores y $D$ tiene los autovalores **en el mismo orden**.

Los autovectores no son únicos: cualquier múltiplo no nulo también sirve. Acá los damos sin fracciones.''')
sec('Problemas básicos')
g1 = [[[3, 0], [8, -1]], [[10, -9], [4, -2]], [[0, 3], [4, 0]], [[-2, -7], [1, 2]], [[0, 0], [0, 0]], [[1, 0], [0, 1]]]
g4 = [[[4, 0, 1], [-2, 1, 0], [-2, 0, 1]], [[3, 0, -5], [Q(1, 5), -1, 0], [1, 1, -2]], [[-2, 0, 1], [-6, -2, 0], [19, 5, -4]], [[-1, 0, 1], [-1, 3, 0], [-4, 13, -1]], [[5, 0, 1], [1, 1, 0], [-7, 1, 0]], [[5, 6, 2], [0, -1, -8], [1, 0, -2]]]
g7 = [[[0, 0, 2, 0], [1, 0, 1, 0], [0, 1, -2, 0], [0, 0, 0, 1]], [[10, -9, 0, 0], [4, -2, 0, 0], [0, 0, -2, -7], [0, 0, 1, 2]]]
AYUDA = {0: '', 1: 'Son las raíces de la ecuación característica.\n\n', 2: 'Para cada autovalor restamos $\\lambda$ en la diagonal, reducimos y resolvemos.\n\n'}
for ini, g in [(1, g1), (4, g4), (7, g7)]:
    for modo, pedido in [(0, 'Hallá la ecuación característica de cada matriz.'), (1, f'Hallá los autovalores de las matrices del ejercicio 6.{ini}.'), (2, f'Hallá bases de los autoespacios de las matrices del ejercicio 6.{ini}.')]:
        ex(f'6.{ini+modo}', pedido + '\n\n' + matrices(g, 'a'), AYUDA[modo] + incisos((ep(A, modo) for A in g), 'a'))
ex('6.10', 'Hallá los autovalores de estas matrices sin hacer cuentas.\n\n' + matrices([[[-1, 6], [0, 5]], [[3, 0, 0], [-2, 7, 0], [4, 8, 1]], s.diag(-Q(1, 3), -Q(1, 3), 1, h)], 'a'),
   'Son matrices triangulares o diagonales: el determinante de $\\lambda I-A$ es el producto de la diagonal, así que **los autovalores son los números de la diagonal**.\n\n' + incisos(['$-1$ y $5$', '$3$, $7$ y $1$', r'$-\frac{1}{3}$ (doble), $1$ y $\frac{1}{2}$'], 'a'))
ex('6.11', 'Hallá los autovalores de $A^9$ para ' + math('A = ' + mat([[1, 3, 7, 11], [0, h, 3, 8], [0, 0, 0, 4], [0, 0, 0, 2]])) + '.',
   r'''$A$ es triangular, así que sus autovalores son $1$, $\frac{1}{2}$, $0$ y $2$.

Si $Av=\lambda v$, al aplicar $A$ otra vez queda $A^2v=\lambda^2v$, y repitiendo, $A^9v=\lambda^9v$. Entonces los autovalores de $A^9$ son las potencias novenas: **1, 1/512, 0 y 512**.''')
D = [[[4, 0, 1], [2, 3, 2], [1, 0, 4]], [[2, 0], [1, 2]], [[2, -3], [1, -1]], [[3, 0, 0], [0, 2, 0], [0, 1, 2]], [[-1, 0, 1], [-1, 3, 0], [-4, 13, -1]], [[2, -1, 0, 1], [0, 2, 1, -1], [0, 0, 3, 2], [0, 0, 0, 3]],
     [[-14, 12], [-20, 17]], [[1, 0], [6, -1]], [[1, 0, 0], [0, 1, 1], [0, 1, 1]], [[2, 0, -2], [0, 3, 0], [0, 0, 3]], [[19, -9, -6], [25, -11, -9], [17, -9, -4]], [[-1, 4, -2], [-3, 4, 0], [-3, 1, 3]], [[5, 0, 0], [1, 5, 0], [0, 1, 5]],
     [[0, 0, 0], [0, 0, 0], [3, 0, 1]], [[-2, 0, 0, 0], [0, -2, 0, 0], [0, 0, 3, 0], [0, 0, 1, 3]], [[-2, 0, 0, 0], [0, -2, 5, -5], [0, 0, 3, 0], [0, 0, 0, 3]]]
for i, A in enumerate(D):
    n = 12 + i; Am = math('A = ' + mat(A))
    if n == 12: q = 'Para ' + Am + ': **a)** hallá los autovalores; **b)** para cada uno, hallá el rango de $\\lambda I-A$; **c)** decidí si $A$ es diagonalizable.'
    elif n <= 17: q = 'Decidí si ' + Am + ' es diagonalizable.'
    elif n <= 21: q = 'Hallá una matriz $P$ que diagonalice a ' + Am + ' y calculá $P^{-1}AP$.'
    else: q = 'Hallá las multiplicidades algebraica y geométrica de cada autovalor de ' + Am + ' y decidí si es diagonalizable. Si lo es, hallá $P$ y $P^{-1}AP$.'
    r = diag_full(A)
    if n == 12:
        assert [(M(A) - e * s.eye(3)).rank() for e in (3, 5)] == [1, 2]
        r += '\n\n**Rangos:** $\\lambda I-A$ tiene el mismo rango que $A-\\lambda I$: 1 para $\\lambda=3$ y 2 para $\\lambda=5$.'
    if n >= 22: r += '\n\nLa multiplicidad algebraica es la que figura al lado de cada autovalor, y la geométrica es la dimensión de su autoespacio.'
    ex(f'6.{n}', q, r)
sec('Problemas avanzados')
ex('6.28', r'Demostrá que, si $\lambda$ es autovalor de una matriz inversible $A$ con autovector $x$, entonces $\frac{1}{\lambda}$ es autovalor de $A^{-1}$ con el mismo autovector.',
   r'''Primero, $\lambda\neq 0$: si fuera cero, tendríamos $Ax=0$ con $x\neq 0$, y eso no pasa en una matriz inversible.

Partimos de $Ax=\lambda x$ y multiplicamos por $A^{-1}$: $x=\lambda A^{-1}x$. Dividimos por $\lambda$: $A^{-1}x=\frac{1}{\lambda}x$. Eso es lo que había que probar.''')
ex('6.29', r'Demostrá que, si $\lambda$ es autovalor de $A$ con autovector $x$ y $s$ es un número, entonces $\lambda-s$ es autovalor de $A-sI$ con el mismo autovector.', r'$(A-sI)x=Ax-sx=\lambda x-sx=(\lambda-s)x$, y $x\neq 0$. Eso es lo que había que probar.')
A = M([[-2, 2, 3], [-2, 3, 2], [-4, 2, 5]]); tr = {e: enteros(B[0]) for e, _, B in A.eigenvects()}; assert set(tr) == {1, 2, 3}
def fam(B, f):
    B = M(B)
    for e, v in tr.items(): assert (B * v - f(e) * v).applyfunc(s.simplify) == s.zeros(3, 1)
    return '; '.join(f'${s.latex(f(e))}$ con ${vtex(tr[e])}$' for e in s.sympify((1, 2, 3))) + '.'
ex('6.30', 'Hallá los autovalores y bases de los autoespacios de ' + math('A = ' + mat(A)) + '. Después usá los ejercicios 6.28 y 6.29 para hallar los de:\n\n' + incisos(['$A^{-1}$', '$A-3I$', '$A+2I$'], 'a'),
   ep(A, 2) + '\n\nLos autovectores no cambian; solo cambian los autovalores.\n\n' + incisos(['Se invierten: ' + fam(A.inv(), lambda e: 1 / e), 'Se les resta 3: ' + fam(A - 3 * s.eye(3), lambda e: e - 3), 'Se les suma 2: ' + fam(A + 2 * s.eye(3), lambda e: e + 2)], 'a'))
