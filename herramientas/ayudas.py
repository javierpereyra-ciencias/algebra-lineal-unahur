"""Funciones que redactan los pasos: reducción por filas, determinantes, rectas, planos y autovalores.
Cada función comprueba con SymPy lo que escribe (assert) antes de devolver el texto.
"""
import re
import sympy as s
from sympy import Matrix as M, Rational as Q

SUB = str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉')


def math(x): return '$`' + str(x) + '`$'
def mat(a, tipo='bmatrix'):
    return f'\\begin{{{tipo}}}' + r' \\ '.join(' & '.join(s.latex(x) for x in row) for row in M(a).tolist()) + f'\\end{{{tipo}}}'
def m(a): return math(mat(a))
def vec(v): return '(' + ', '.join(str(x) for x in v).replace('-', '−') + ')'
def vtex(v): return '(' + r',\ '.join(s.latex(x) for x in v) + ')'
def y_lista(xs):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' y ' + xs[-1]


def nombres(n, v):
    return list(s.symbols(f'{v}_1:{n+1}')) if len(v) == 1 else [s.Symbol(c) for c in v[:n]]


def lineal(coefs, xs):
    """Suma de términos en el orden de las incógnitas."""
    out = ''
    for c, x in zip(coefs, xs):
        if c == 0: continue
        t = s.latex(abs(c)) if c.is_number else s.latex(c)
        t = ('' if c in (1, -1) else t + ' ') + s.latex(x)
        out += (' - ' if out else '-') + t if c.is_number and c < 0 else (' + ' if out else '') + t
    return out or '0'


def eqs(A, b, v='x'):
    A = M(A); b = M(b); xs = nombres(A.cols, v)
    return '; '.join(math(lineal(A[i, :], xs) + ' = ' + s.latex(b[i])) for i in range(A.rows))


# ---------- Reducción por filas ----------
def fila(i): return 'F' + str(i + 1).translate(SUB)
def coef(c): return '' if c == 1 else str(c)


def dividir(i, c):
    return f'{fila(i)} → ' + (f'−{fila(i)}' if c == -1 else f'{fila(i)}/{c}' if c > 0 else f'{fila(i)}/(−{-c})')


def reduccion(a, limite, subir=True):
    """Gauss con enteros; recién al final se dividen los pivotes. Devuelve la matriz y las etapas."""
    a = M(a).as_mutable(); etapas = []; pivotes = []
    def cerrar(ops):
        if ops: etapas.append((ops, a.copy()))
    ops = []
    for i in range(a.rows):
        d = s.ilcm(1, *[s.denom(x) for x in a[i, :]])
        if d != 1:
            a[i, :] = a[i, :] * d; ops.append(f'{fila(i)} → {d}{fila(i)}')
    cerrar(ops)
    def anular(k, i, j, ops):
        p, q = a[i, j], a[k, j]
        if q == 0: return
        g = s.igcd(p, q); p = p / g; q = q / g
        if p < 0: p, q = -p, -q
        a[k, :] = p * a[k, :] - q * a[i, :]
        ops.append(f'{fila(k)} → {coef(p)}{fila(k)} {"−" if q > 0 else "+"} {coef(abs(q))}{fila(i)}')
    i = 0
    for j in range(limite):
        if i == a.rows: break
        filas = [k for k in range(i, a.rows) if a[k, j] != 0]
        if not filas: continue
        ops = []
        k = next((k for k in filas if abs(a[k, j]) == 1), filas[0])
        if k != i:
            a.row_swap(k, i); ops.append(f'{fila(i)} ↔ {fila(k)}')
        c = s.igcd(*a[i, :]) * (-1 if a[i, j] < 0 else 1)
        if c != 1:
            a[i, :] = a[i, :] / c; ops.append(dividir(i, c))
        for k in range(i + 1, a.rows): anular(k, i, j, ops)
        cerrar(ops); pivotes.append((i, j)); i += 1
    if subir:
        for i, j in reversed(pivotes):
            ops = []
            for k in range(i): anular(k, i, j, ops)
            cerrar(ops)
        ops = []
        for i, j in pivotes:
            p = a[i, j]
            if p != 1:
                a[i, :] = a[i, :] / p; ops.append(dividir(i, p))
        cerrar(ops)
    return a, etapas


def mostrar(inicial, etapas):
    out = m(inicial)
    for ops, A in etapas: out += '\n\n' + '; '.join(ops) + ':\n\n' + m(A)
    return out


CLASE = {'SCD': '**Sistema compatible determinado (SCD): tiene solución única.**',
         'SCI': '**Sistema compatible indeterminado (SCI): tiene infinitas soluciones.**',
         'SI': '**Sistema incompatible: no tiene solución.**'}


def solve_system(A, b, v='x', comprobar=True):
    A = M(A); b = M(b); aug = A.row_join(b); xs = nombres(A.cols, v)
    rank, r, n = A.rank(), aug.rank(), A.cols
    R, etapas = reduccion(aug, n, subir=r == rank)
    out = 'Escribimos la matriz ampliada y reducimos por filas:\n\n' + mostrar(aug, etapas) + '\n\n'
    if r != rank:
        i = next(i for i in range(R.rows) if all(x == 0 for x in R[i, :-1]) and R[i, -1] != 0)
        return out + f'La fila {i+1} dice ' + math(f'0 = {s.latex(R[i, -1])}') + ', que es imposible. ' + CLASE['SI']
    assert R == aug.rref()[0]
    sol = next(iter(s.linsolve((A, b), *xs)))
    assert all(s.simplify(z) == 0 for z in A * M(sol) - b)
    if rank == n:
        out += CLASE['SCD'] + '\n\n' + math(r',\quad '.join(f'{s.latex(x)} = {s.latex(z)}' for x, z in zip(xs, sol)))
        if comprobar and any(b):
            def par(z): return s.latex(z) if z >= 0 else r'\left(' + s.latex(z) + r'\right)'
            def cuenta(i):
                t = ''
                for c, z in zip(A[i, :], sol):
                    if c == 0: continue
                    t += (' - ' if t else '-') if c < 0 else (' + ' if t else '')
                    t += (s.latex(abs(c)) + r' \cdot ' if abs(c) != 1 else '') + par(z)
                return math(t + ' = ' + s.latex(b[i]))
            out += '\n\n**Verificación.** ' + '; '.join(cuenta(i) for i in range(A.rows)) + '.'
        return out
    piv = aug.rref()[1]; libres = [xs[i] for i in range(n) if i not in piv]
    out += CLASE['SCI'] + '\n\n' + '; '.join(math(f'{s.latex(xs[i])} = {s.latex(s.expand(sol[i]))}') for i in piv)
    return out + ', con ' + y_lista(math(s.latex(x)) for x in libres) + (' libre.' if len(libres) == 1 else ' libres.')


def ejemplos(A, b, v='x', valores=(0, 1, 2)):
    xs = nombres(M(A).cols, v); sol = M(next(iter(s.linsolve((M(A), M(b)), *xs))))
    return '; '.join(vec(sol.subs({x: k for x in xs})) for k in valores)


# ---------- Determinantes e inversas ----------
def det(A):
    A = M(A); d = A.det(); n = A.cols
    if n == 2:
        def p(z): return s.latex(z) if z >= 0 else f'({s.latex(z)})'
        return math(rf'{p(A[0,0])} \cdot {p(A[1,1])} - {p(A[0,1])} \cdot {p(A[1,0])} = {s.latex(d)}') + '.'
    menores = [(j, A[0, j], A.minor_submatrix(0, j)) for j in range(n) if A[0, j] != 0]
    out = 'Desarrollamos por la primera fila, con signos alternados +, −, +' + (', −' if n > 3 else '')
    out += ('. Los menores son:' if len(menores) > 1 else '. El único menor que cuenta es:') + '\n\n'
    out += '\n\n'.join(math(f'M_{{1{j+1}}} = ' + mat(B, 'vmatrix') + f' = {s.latex(B.det())}') for j, _, B in menores)
    t = ''; total = 0
    for j, c, B in menores:
        k = c * (-1) ** j; db = B.det(); total += k * db
        t += ((' - ' if t else '-') if k < 0 else (' + ' if t else '')) + (f'{abs(k)} \\cdot ' if abs(k) != 1 else '') + (str(db) if db >= 0 else f'({db})')
    assert total == d
    return out + '\n\nEntonces el determinante es ' + math(rf'{t} = {s.latex(d)}') + '.'


def inv(A):
    A = M(A); n = A.rows
    R, etapas = reduccion(A.row_join(s.eye(n)), n); B = R[:, n:]
    assert A * B == s.eye(n) and B == A.inv()
    return ('Ponemos la identidad a la derecha y reducimos por filas hasta que aparezca a la izquierda:\n\n'
            + mostrar(A.row_join(s.eye(n)), etapas) + '\n\n**Inversa:** ' + m(B))


# ---------- Rectas y planos ----------
X, Y, Z, T = s.symbols('x y z t')


def normalizar(n, b):
    n = M(n); b = s.sympify(b); c = s.igcd(*n, b) * (-1 if next(x for x in n if x != 0) < 0 else 1)
    return n / c, b / c


def implicita(n, b):
    n, b = normalizar(n, b)
    return lineal(n, (X, Y, Z)) + ' = ' + s.latex(b)


def line(P, v):
    P = M(P); v = M(v); expr = P + T * v
    out = 'Vectorial: ' + math(('(x,y)' if len(P) == 2 else '(x,y,z)') + f' = {vtex(P)} + t\\,{vtex(v)}')
    out += '. Paramétricas: ' + ', '.join(math(f'{x} = {s.latex(s.expand(y))}') for x, y in zip('xyz', expr))
    if len(P) == 2:
        n = M([v[1], -v[0]]); out += '. Implícita: ' + math(implicita(n, n.dot(P)))
    return out + '.'


def plane(P, n):
    P = M(P); n = M(n); b = n.dot(P); base = [enteros(w) for w in M(1, 3, list(n)).nullspace()]
    assert all(n.dot(w) == 0 for w in base)
    return ('Ecuación: ' + math(implicita(n, b)) + '. Vectorial: '
            + math(f'(x,y,z) = {vtex(P)} + s\\,{vtex(base[0])} + t\\,{vtex(base[1])}') + '.')


def line_inter(P, v, R, w):
    P = M(P); v = M(v); R = M(R); w = M(w); A = M.hstack(v, -w); b = R - P
    if A.rank() != A.row_join(b).rank():
        return ('Las direcciones son proporcionales y no comparten puntos: son **paralelas distintas**, sin intersección.' if A.rank() == 1
                else 'Las direcciones no son proporcionales, pero al igualar las tres coordenadas no hay solución: son **alabeadas** (no se cortan ni son paralelas).')
    if A.rank() == 1: return 'Las direcciones son proporcionales y comparten un punto: son **la misma recta**.'
    sol = A.gauss_jordan_solve(b)[0]; X0 = P + sol[0] * v; assert X0 == R + sol[1] * w
    return f'Igualando coordenadas queda {math(f"t = {s.latex(sol[0])}")} en L₁ y {math(f"u = {s.latex(sol[1])}")} en L₂. **Se cortan en el punto {vec(X0)}.**'


def line_plane(P, v, n, b):
    P = M(P); v = M(v); n = M(n); c = n.dot(v); k = n.dot(P); b = s.sympify(b)
    if c == 0:
        return ('Al reemplazar la recta en el plano, el parámetro se cancela y queda ' + math(f'{s.latex(k)} = {s.latex(b)}') + ', '
                + ('que siempre se cumple: **la recta está contenida en el plano**.' if k == b else 'que es falso: **la recta es paralela al plano y no lo corta**.'))
    t0 = (b - k) / c
    return 'Al reemplazar la recta en el plano queda ' + math(f'{s.latex(k + c * T)} = {s.latex(b)}') + ', o sea ' + math(f't = {s.latex(t0)}') + f'. **Se cortan en el punto {vec(P + t0 * v)}.**'


# ---------- Independencia, bases ----------
def enteros(v):
    """Múltiplo del vector sin denominadores numéricos."""
    v = M(v).applyfunc(lambda z: s.expand(s.radsimp(z)))
    d = s.ilcm(1, *[s.denom(s.together(z)) for z in v])
    v = (v * d).applyfunc(s.expand)
    if all(z.is_integer for z in v):
        g = s.igcd(*v); v = v / g if g > 1 else v
        if next(z for z in v if z != 0) < 0: v = -v
    return v


def combinacion(coefs, nombres_):
    t = ''
    for c, x in zip(coefs, nombres_):
        if c == 0: continue
        t += (' − ' if t else '−') if c < 0 else (' + ' if t else '')
        t += ('' if abs(c) == 1 else (str(abs(c)) if abs(c).is_integer else f'({abs(c)})') + ('·' if x[0] == '(' else '')) + x
    return t


def v_(i): return 'v' + str(i + 1).translate(SUB)


def span(vectors):
    A = M.hstack(*[M(v) for v in vectors]); R, piv = A.rref()
    out = 'Ponemos los vectores como columnas y reducimos: ' + m(A) + ' → ' + m(R) + '.\n\n'
    out += ('Hay pivotes en las columnas ' if len(piv) > 1 else 'Hay un solo pivote, en la columna ') + y_lista(str(i + 1) for i in piv)
    return out + '. **Base:** {' + ', '.join(vec(A[:, i]) for i in piv) + f'}}. **Dimensión:** {len(piv)}.'


def independence(items, etiqueta=True):
    out = []
    for i, vs in enumerate(items):
        A = M.hstack(*map(M, vs)); R, piv = A.rref(); nul = A.nullspace(); n = A.cols
        t = (f'**{i+1})** ' if etiqueta else '') + m(A) + ' → ' + m(R) + f'. Hay {len(piv)} ' + ('pivote' if len(piv) == 1 else 'pivotes') + f' para {n} vectores: son **linealmente '
        t += 'independientes (LI)**.' if len(piv) == n else 'dependientes (LD)**.'
        if nul:
            c = enteros(nul[0]); assert A * c == s.zeros(A.rows, 1)
            t += ' Por ejemplo, ' + combinacion(c, [v_(j) for j in range(n)]) + ' = 0.'
        out.append(t)
    return '\n\n'.join(out)


def combinations(vectors, targets, etiquetas=None):
    A = M.hstack(*map(M, vectors)); out = []
    for i, b in enumerate(targets):
        t = (f'**{i+1})** ' if len(targets) > 1 else '') + solve_system(A, b, 'c', comprobar=False)
        if A.rank() == A.row_join(M(b)).rank():
            c = A.gauss_jordan_solve(M(b))[0]; assert A * c == M(b)
            if any(c): t += '\n\n**Entonces** ' + ('la matriz' if etiquetas else vec(b)) + ' = ' + combinacion(c, etiquetas or [vec(w) for w in vectors]) + '.'
            else: t += '\n\nEs combinación lineal con todos los coeficientes iguales a cero.'
        else: t += ' La matriz **no** es combinación lineal de A, B y C.' if etiquetas else ' El vector **no** es combinación lineal de los dados.'
        out.append(t)
    return '\n\n'.join(out)


def nullbasis(A):
    A = M(A); r = A.rank(); B = [enteros(v) for v in A.nullspace()]
    assert len(B) == A.cols - r and all(A * v == s.zeros(A.rows, 1) for v in B)
    out = m(A) + ' → ' + m(A.rref()[0]) + f'.\n\nEl rango es {r} y hay {A.cols} incógnitas, así que la **dimensión es {A.cols} − {r} = {A.cols - r}**. '
    return out + ('**Base:** {' + ', '.join(vec(v) for v in B) + '}.' if B else 'La única solución es el vector nulo, por eso la base es vacía.')


def row_col(A):
    A = M(A); R, piv = A.rref(); r = len(piv); F = [enteros(R[i, :].T) for i in range(r)]
    assert M.hstack(*F).T.rref()[0][:r, :] == R[:r, :]
    return (m(A) + ' → ' + m(R) + '.\n\nBase del espacio de filas (filas no nulas de la reducida, sin fracciones): {' + ', '.join(vec(v) for v in F)
            + '}.\n\nBase del espacio de columnas (columnas de la matriz original donde hay pivote): {' + ', '.join(vec(A[:, i]) for i in piv) + f'}}. **Rango: {r}.**')


# ---------- Autovalores ----------
lam = s.Symbol('lambda')


def ep(A, mode):
    """mode 0: ecuación característica; 1: autovalores; 2: autoespacios."""
    A = M(A); n = A.rows; P = A.charpoly(lam).as_expr()
    out = math(r'\det(\lambda I - A) = ' + mat(lam * s.eye(n) - A, 'vmatrix')) + ' = ' + math(s.latex(s.factor(P)))
    if mode == 0: return out + '.\n\n**Ecuación característica:** ' + math(s.latex(s.expand(P)) + ' = 0') + '.'
    vals = sorted(A.eigenvects(), key=lambda t: (not t[0].is_real, s.N(s.re(t[0])), s.N(s.im(t[0]))))
    mult = {1: 'simple', 2: 'doble', 3: 'triple'}
    out += '.\n\n**Autovalores:** ' + ', '.join(math(s.latex(e)) + f' ({mult[al]})' for e, al, _ in vals) + '.'
    if any(not e.is_real for e, _, _ in vals): out += ' Los que tienen ' + math('i') + ' son complejos, no reales.'
    if mode < 2: return out
    for e, al, B in vals:
        B = [enteros(v) for v in B]
        assert all((A * v - e * v).applyfunc(s.simplify) == s.zeros(n, 1) for v in B)
        out += '\n\n**Para** ' + math(r'\lambda = ' + s.latex(e)) + ':'
        if e.is_rational: out += ' ' + math(r'A - \lambda I = ' + mat(A - e * s.eye(n))) + ' → ' + m((A - e * s.eye(n)).rref()[0]) + '.'
        out += ' Base del autoespacio: ' + ', '.join(math(vtex(v)) for v in B) + f' (dimensión {len(B)}).'
    return out


def matriz_p(A):
    cols = []; ds = []
    for e, _, B in sorted(A.eigenvects(), key=lambda t: t[0]):
        for v in B: cols.append(enteros(v)); ds.append(e)
    P = M.hstack(*cols); D = s.diag(*ds); assert P * D * P.inv() == A
    return P, D


def diag_full(A):
    A = M(A); out = ep(A, 2); n = A.rows
    if A.is_diagonalizable(reals_only=True):
        P, D = matriz_p(A)
        return out + f'\n\nLas dimensiones suman {n}: **es diagonalizable**. Con ' + math('P = ' + mat(P)) + ' resulta ' + math('P^{-1}AP = ' + mat(D)) + '.'
    if A.is_diagonalizable(): return out + '\n\nComo hay autovalores complejos, **no es diagonalizable en los reales** (en los complejos sí).'
    malos = [(e, al, len(B)) for e, al, B in A.eigenvects() if len(B) < al]
    return out + '\n\n**No es diagonalizable:** ' + '; '.join(math(r'\lambda = ' + s.latex(e)) + f' tiene multiplicidad algebraica {al}, pero su autoespacio tiene dimensión {g}' for e, al, g in malos) + '.'


def eigen(A, power):
    A = M(A); P, D = matriz_p(A)
    out = ep(A, 2) + '\n\nCon ' + math('P = ' + mat(P)) + ', ' + math('D = ' + mat(D)) + ' y ' + math('P^{-1} = ' + mat(P.inv())) + ' vale ' + math('A = PDP^{-1}') + '.'
    B = P * D ** power * P.inv(); assert B == A ** power
    out += '\n\nPor eso ' + math(f'A^{{{power}}} = PD^{{{power}}}P^{{-1}}')
    return out + (' = ' + m(B) + '.' if power <= 20 else ', donde solo hay que elevar a la potencia los autovalores de la diagonal.')
