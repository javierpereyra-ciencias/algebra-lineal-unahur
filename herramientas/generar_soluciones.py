"""Genera ejercicios reformulados y soluciones verificadas simbólicamente.
Ejecutar con Python 3 y sympy. No descarga ni redistribuye los PDFs de la cátedra.
"""
from pathlib import Path
import sympy as s
from sympy import Matrix as M, Rational as Q
from collections import defaultdict
ROOT = Path(__file__).resolve().parents[1]
documents = defaultdict(list)
titles = {}
def doc(path,title,intro):
    titles[path]=title
    documents[path].append(f"# {title}\n\n[← Volver al índice]({'../' * path.count('/')}README.md) · [Descargar en PDF]({Path(path).parent.name}.pdf)\n\n{intro}\n\n> Material de estudio no oficial, elaborado con asistencia de IA. Las consignas se reformulan.\n")
def ex(path,num,question,solution):
    documents[path].append(f"### Ejercicio {num}\n\n{question}\n\n<details>\n<summary><b>Ver solución</b></summary>\n\n{solution}\n\n</details>\n")
def sec(path,title,body): documents[path].append(f"## {title}\n\n{body}\n")
def vec(v): return '('+', '.join(map(str,v))+')'
def mat(a): return '\\begin{bmatrix}' + r' \\ '.join(' & '.join(s.latex(x) for x in row) for row in M(a).tolist()) + r'\end{bmatrix}'
def math(x): return '$`'+str(x)+'`$'
def disp(x): return '\n\n$$\n'+x+'\n$$\n\n'
def m(a): return math(mat(a))
def eqs(A,b):
    A=M(A); b=M(b)
    v=s.symbols(f'x_1:{A.cols+1}')
    return '; '.join(math(s.latex(sum(A[i,j]*v[j] for j in range(A.cols)))+'='+s.latex(b[i])) for i in range(A.rows))
def elimination(a,limit=None):
    a=M(a); orig=a.copy(); limit=a.cols if limit is None else limit
    i=0; steps=[]
    for j in range(limit):
        pivot=next((k for k in range(i,a.rows) if a[k,j]!=0),None)
        if pivot is None: continue
        if pivot!=i:
            a.row_swap(pivot,i);steps.append(f'F{i+1} ↔ F{pivot+1}')
        p=a[i,j]
        if p!=1:
            a.row_op(i,lambda v,k:v/p);steps.append(f'F{i+1} ← F{i+1}/({p})')
        for k in range(a.rows):
            if k==i:continue
            q=a[k,j]
            if q!=0:
                a.row_op(k,lambda v,l:v-q*a[i,l]);steps.append(f'F{k+1} ← F{k+1} − ({q})F{i+1}')
        i+=1
        if i==a.rows:break
    return a,steps
def solve_system(A,b):
    A=M(A);b=M(b);aug=A.row_join(b)
    R,ops=elimination(aug)
    assert R==aug.rref()[0]
    rank=A.rank();r=aug.rank();n=A.cols
    ans='**Idea.** Construimos la aumentada y reducimos por Gauss–Jordan.\n\n'+m(aug)+' → '+m(R)+'.\n\n'
    ans+='Operaciones: '+('; '.join(ops) or 'ya reducida')+'.\n\n'
    ans+=f'Rangos: r(A)={rank}, r([A|b])={r}, incógnitas={n}. '
    if r!=rank: return ans+'Hay una fila contradictoria; **SI (sin solución)**.'
    x=s.symbols(f'x_1:{n+1}'); sol=next(iter(s.linsolve((A,b),*x)))
    assert all(s.simplify(z)==0 for z in A*M(sol)-b)
    ans+=f'**{"SCD" if rank==n else "SCI"}**. Solución: '+math(s.latex(sol))+'.'
    if rank<n:
        piv=A.rref()[1];free=[f'x_{i+1}' for i in range(n) if i not in piv];ans+=' Variables libres: '+', '.join(free)+'.'
    return ans+' Se verifica sustituyendo en las ecuaciones originales.'
def syscase(A,b):return f'- {eqs(A,b)}\n\n  {solve_system(A,b)}'
def inv(A):
    A=M(A);n=A.rows;D=A.det();out=f'Determinante: {D}. '
    if D==0:return out+'No es invertible (matriz singular).'
    R,ops=elimination(A.row_join(s.eye(n)),n); B=R[:,n:]
    assert A*B==s.eye(n) and B==A.inv()
    return out+'Reducimos '+m(A.row_join(s.eye(n)))+' por '+('; '.join(ops) or 'ninguna operación')+'. Obtenemos '+m(R)+'. **Inversa:** '+m(B)+'. Se verifica AA⁻¹=I.'
def det(A):
    A=M(A); d=A.det(); return f'Desarrollo por la primera fila: '+ ' + '.join(f'({A[0,j]})·({(-1)**j})·({A.minor_submatrix(0,j).det()})' for j in range(A.cols))+f' = **{d}**.'
def eigen(A,power=None):
    A=M(A); x=s.Symbol('λ');p=A.charpoly(x).as_expr()
    out='**Idea.** Resolver det(λI − A)=0 y luego (A−λI)v=0.\n\nPolinomio: '+math(s.latex(s.factor(p)))+'.\n\n'
    for e,al,basis in A.eigenvects():
        assert all(A*v==e*v for v in basis)
        out+=f'- λ = {e}; multiplicidad algebraica {al}; base del autoespacio: '+', '.join(vec(v) for v in basis)+'.\n'
    if A.is_diagonalizable(reals_only=True):
        P,D=A.diagonalize(reals_only=True);assert P*D*P.inv()==A
        out+='\nP = '+m(P)+', D = '+m(D)+', P⁻¹ = '+m(P.inv())+'. Por lo tanto A=PDP⁻¹.'
        if power is not None:
            B=P*D**power*P.inv();assert B==A**power
            if power>20: out+=' Para '+math(f'A^{{{power}}}=PD^{{{power}}}P^{{-1}}')+', se eleva cada autovalor a '+str(power)+' sin expandir los enteros enormes.'
            else:out+=f' A^{power} = PD^{power}P⁻¹ = '+m(B)+'.'
    else:out+='\nNo hay una base real de autovectores, por lo que no es diagonalizable sobre ℝ.'
    return out
def span(vectors,target=None):
    A=M.hstack(*[M(v) for v in vectors]); R,piv=A.rref(); B=[A[:,i] for i in piv]; rank=len(piv)
    out='Columnas generadoras: '+m(A)+'. Reducida: '+m(R)+f'. Pivotes en columnas {", ".join(str(i+1) for i in piv)}; rango {rank}. Base: '+', '.join(vec(v) for v in B)+f'. Dimensión {rank}.'
    if target is not None:
        out+='\n\n'+solve_system(A,M(target))
    return out
# UNIDAD 1
p='unidad-1/README.md'
doc(p,'Unidad 1 · Sistemas de ecuaciones lineales','Guía de problemas de Álgebra Lineal 2026, numeración 1.1–1.17.')
sec(p,'Lo que hay que saber','- Gauss elimina debajo de los pivotes; Gauss–Jordan también arriba.\n- Rouché–Frobenius: si los rangos difieren, SI; si son iguales al número de incógnitas, SCD; si son iguales y menores, SCI.\n- Un sistema homogéneo siempre admite el cero. Es no trivial si y solo si tiene variables libres.')
sec(p,'Problemas básicos','Intentá cada inciso antes de abrirlo.')
ex(p,'1.1','¿(8,1,2) satisface x+2y−3z=4?','Sustitución: 8+2−6=4. **Sí**.')
ex(p,'1.2','Comprobar (3,2,1,0) y (1,2,4,5) en x₁+2x₂−4x₃+x₄=3.','u: 3+4−4+0=3, sí. v: 1+4−16+5=−6, no.')
single=[([[2,-4]],[0]),([[3,Q(-1,2)]],[9]),([[1,1,1]],[1]),([[13,-26,39]],[13])]
ex(p,'1.3','Parametrizar cada ecuación y obtener tres soluciones particulares.', '\n\n'.join(f'**{i+1}.** '+syscase(A,b)+ '\n\n Ejemplos: '+ '; '.join(vec(next(iter(s.linsolve((M(A),M(b))))).subs({}) if False else [s.simplify(v.subs(dict(zip(sorted(set().union(*(x.free_symbols for x in sol)),key=str),[k]*len(set().union(*(x.free_symbols for x in sol))))))) for v in sol]) for k in range(3)) for i,(A,b) in enumerate(single) for sol in [next(iter(s.linsolve((M(A),M(b)),*s.symbols(f"x_1:{len(A[0])+1}"))))]))
systems4=[([[1,-2],[3,4],[2,-1]],[0,-1,3]),([[1,0,1],[-1,2,-1]],[1,3]),([[1,0,1,0,0],[0,2,-1,0,1],[0,0,2,1,0]],[1,2,3]),([[1,0],[0,1]],[1,2])]
ex(p,'1.4','Traducir los cuatro sistemas a matrices aumentadas.','\n\n'.join(f'**{chr(97+i)}.** '+eqs(A,b)+' → '+m(M(A).row_join(M(b))) for i,(A,b) in enumerate(systems4)))
aug5=[[[1,0,-1,2],[2,1,1,3],[0,-1,2,4]],[[1,0,0],[0,1,0],[1,-1,1]],[[1,2,3,4,5],[5,4,3,2,1]],[[1,0,0,0,1],[0,1,0,0,2],[0,0,1,0,3],[0,0,0,1,4]]]
ex(p,'1.5','Reconstruir las ecuaciones a partir de las aumentadas.','\n\n'.join(f'**{i+1}.** '+m(A)+' → '+eqs(M(A)[:,:-1],M(A)[:,-1]) for i,A in enumerate(aug5)))
ex(p,'1.6','Reconocer las seis matrices escalonadas de la guía.','1. No: fila nula encima de fila no nula. 2. Sí: pivotes en columnas 1 y 2. 3. Sí: fila nula al final. 4. No: los dos primeros pivotes quedan en la columna 1. 5. Sí: pivotes 2, 1 y 3 (no deben ser necesariamente unos). 6. Sí: matriz nula.')
ex(p,'1.7','Reconocer las seis matrices escalonadas reducidas.','1. No: fila nula intermedia. 2. No: pivotes desordenados. 3. No: hay un 1 encima del pivote de columna 2. 4. Sí: pivotes unitarios en columnas 1, 3 y 5, únicos en sus columnas. 5. No: pivotes en columnas 1, 3, 2. 6. Sí: las dos primeras columnas forman I₂.')
sys8=[
([[-6,2],[1,1]],[2,5]),([[2,-1],[4,5]],[3,7]),([[-6,2],[-6,-4]],[2,-2]),([[6,2],[3,1]],[1,2]),
([[0,-1,-1],[1,0,1],[3,2,0]],[7,2,-5]),([[1,1,-1],[2,-4,3],[-5,13,-10]],[0,0,0]),
([[1,2,0],[2,3,-2],[-1,0,6]],[-3,-10,9]),([[1,3,-1],[-2,1,3],[4,2,1]],[4,9,11]),
([[1,2,-1],[2,5,2],[1,4,7]],[4,9,6]),([[0,1,-2],[2,-1,1],[4,-1,0]],[-5,-2,-4]),
([[1,0,1],[1,1,-1],[1,-1,3]],[0,0,0]),([[1,1,2],[-1,-2,3],[3,-7,4]],[8,1,10]),
([[2,2,2],[-2,5,2],[-7,7,1]],[0,0,0]),([[1,-1,2,-1],[2,1,-2,-2],[-1,2,-4,1],[3,0,0,-3]],[-1,-2,1,-3]),
([[2,-3],[2,1],[3,2]],[-2,1,1]),([[3,2,-1],[5,3,2],[3,1,3],[11,7,0]],[-15,0,11,-30]),
([[4,-8],[3,-6],[-2,4]],[12,9,-6]),([[5,2,6],[-2,1,3]],[0,0]),([[1,-2,1,-4],[1,3,7,2],[1,-12,-11,-16]],[1,2,5])]
ex(p,'1.8','Resolver y clasificar los 19 sistemas mediante eliminación. Se identifican por el inciso y las ecuaciones.','\n\n'.join(f'**Inciso {i+1}.**\n\n'+syscase(A,b) for i,(A,b) in enumerate(sys8)))
word=[('Precios de gaseosa y agua',[[5,4],[4,6]],[705,760]),('Habitaciones dobles y simples',[[1,1],[2,1]],[50,87]),('Conejos y gallinas',[[1,1],[4,2]],[61,196]),('Camiones grandes, medianos, pequeños (carga en toneladas)',[[1,1,1],[15,10,5],[400,300,100]],[60,475,12500]),('Precio por litro de vino, kg de jamón y litro de aceite',[[24,6,12],[-3,0,1],[-4,1,-4]],[156,0,0]),('Hombres, mujeres y niños',[[1,1,1],[1,1,-2],[1,3,-2]],[30,0,20])]
ex(p,'1.9','Modelar las seis situaciones de la guía con sistemas y resolver.','\n\n'.join(f'**{i+1}. {label}.** Las incógnitas respetan el orden del título.\n\n'+syscase(A,b) for i,(label,A,b) in enumerate(word)))
ex(p,'1.10','Determinar si los cuatro sistemas homogéneos admiten soluciones no triviales sin resolverlos.','1. Sí: 3 ecuaciones, 4 incógnitas. 2. No: triangular, diagonal (1,1,5) no nula. 3. Sí: 2 ecuaciones, 3 incógnitas. 4. Sí: la segunda fila es el doble de la primera; rango 1.')
hom=[[[2,1,3],[1,2,0],[0,1,1]],[[3,1,1,1],[5,-1,1,-1]],[[2,-4,1,1],[1,-5,2,0],[0,-2,-2,-1],[1,3,0,1],[1,-2,-1,1]],[[1,6,-2],[2,-4,1]]]
ex(p,'1.11','Resolver los cuatro sistemas homogéneos.','\n\n'.join(f'**{i+1}.** '+syscase(A,[0]*len(A)) for i,A in enumerate(hom)))
sec(p,'Problemas avanzados','En los ejercicios con parámetros es indispensable tratar por separado los valores que anulan un pivote.')
a,k,l=s.symbols('a k lambda',real=True)
A=M([[1,1,-1],[-a,-a-1,a+2],[-1,-1,3]]);b=M([-1,8,6]);v=M([Q(5,2),-1,Q(5,2)]) 
ex(p,'1.12','Si (5/2,−1,5/2) resuelve las ecuaciones dadas, hallar α y decidir unicidad.','Sustituir en la segunda da α+6=8; α=2. '+solve_system(A.subs(a,2),b))
A=M([[2*k,-3,1],[-1,k,-3],[9,2,-2]]);b=M([7,0,7]);ex(p,'1.13','Determinar k si (1,2,3) es solución y resolver después para k=2.','La primera ecuación exige 2k−6+3=7, k=5. La segunda −1+2k−9=0 también k=5; la tercera 9+4−6=7. Para k=2: '+solve_system(A.subs(k,2),b))
A=M([[-2,3,5],[4,-2,-8],[2,-1,k]]);b=M([2,2,-1]);ex(p,'1.14','Clasificar el sistema de la guía en función de k.','A='+m(A)+', b='+m(b)+'. det(A)='+math(s.latex(s.factor(A.det())))+'. Si k≠−4, SCD. Si k=−4, la tercera fila de coeficientes es la mitad de la segunda pero el término independiente debería ser 1 y es −1: SI. No tiene caso SCI.')
A=M([[1,2,-3],[3,-1,5],[4,1,a*a-14]]);b=M([4,2,a+2]);ex(p,'1.15','Clasificar el sistema de la guía según a.','A='+m(A)+', b='+m(b)+'. F₃−F₁−F₂ da (a²−16)z=a−4. Si a≠±4, SCD; a=−4, contradicción (SI); a=4, ecuación 0=0 y las dos primeras son LI (SCI).')
ex(p,'1.16','Probar que una matriz 2×2 con ad−bc≠0 reduce a I₂ y que Ax=b es un SCD.','Si a≠0, F₂←F₂−(c/a)F₁ deja pivote (ad−bc)/a≠0; normalizando ambos pivotes y anulando arriba se obtiene I₂. Si a=0, −bc≠0, cambiamos filas y reducimos como antes. Las operaciones son invertibles; aplicadas a [A|b], dejan [I|d]. Por eso x=d es único.')
ex(p,'1.17','¿Para qué λ el sistema homogéneo con matriz '+m([[l-3,1],[1,l-3]])+' admite soluciones no nulas?','det=(λ−3)²−1=(λ−4)(λ−2). La nulidad del determinante equivale a rango menor que 2. **λ=2 o λ=4**; para los demás solo x=y=0.')
# PARCIALES Y FINALES
def exam(path,title,source):doc(path,title,f'Modelo histórico UNAHUR. Fuente de referencia: {source}. Consignas abreviadas/reformuladas; no se adjunta el original.')
def e(p,n,q,a): ex(p,n,q,a)
p='parciales/2024-primer-parcial/README.md';exam(p,'Primer parcial · 2024','Primer Parcial Álgebra Lineal, primer cuatrimestre 2024.')
A=M([[1,1,1],[1,3,3],[1,3,4]])
e(p,'1','Calcular la inversa por Gauss–Jordan de '+m(A)+' y resolver Ax=(1,1,1)ᵀ.',inv(A)+'\n\nAplicamos A⁻¹b: '+m(A.inv()*M([1,1,1]))+'.')
A=M([[2,1,0],[3,Q(5,2),1],[-2,3,0]]); E21=s.eye(3); E21[1,0]=-Q(3,2); E31=s.eye(3);E31[2,0]=1; E32=s.eye(3); E32[2,1]=-4; MM=E32*E31*E21; U=MM*A
assert U.is_upper
e(p,'2','Construir las matrices elementales que triangularizan '+m(A)+' y su producto M.','Eliminamos a₂₁ con F₂←F₂−3/2F₁; a₃₁ con F₃←F₃+F₁; a₃₂ con F₃←F₃−4F₂.\n\nE₂₁='+m(E21)+', E₃₁='+m(E31)+', E₃₂='+m(E32)+'.\n\nM=E₃₂E₃₁E₂₁='+m(MM)+'. U=MA='+m(U)+'. El orden del producto importa.')
e(p,'3','Determinar si los conjuntos en ℝ³ definidos por 2b₁−b₂+3b₃=0 y b₁b₂=0 son subespacios.','**a)** Sí: núcleo del funcional (b₁,b₂,b₃)↦2b₁−b₂+3b₃; contiene 0 y es cerrado por combinaciones lineales.\n\n**b)** No: (1,0,0) y (0,1,0) pertenecen, su suma (1,1,0) no.')
A=M([[1,-1,2,4,6],[1,-1,3,7,11],[0,0,1,3,5]]);b=M([1,2,1]);part=A.gauss_jordan_solve(b)[0];part=part.subs({x:0 for x in part.free_symbols})
e(p,'4','Escalonar [A|b] con A='+m(A)+' y b='+m(b)+'; hallar solución particular y especiales del homogéneo.',solve_system(A,b)+'\n\nPivotes: x₁,x₃; libres: x₂,x₄,x₅. Particular '+vec(part)+'. Base de soluciones homogéneas: '+', '.join(vec(v) for v in A.nullspace())+'. La solución general es la particular más una combinación lineal de estos tres vectores.')
p='parciales/2024-segundo-parcial/README.md';exam(p,'Segundo parcial · 2024','Segundo Parcial Álgebra Lineal, primer cuatrimestre 2024.')
e(p,'1','Obtener una base entera, dimensión e interpretación geométrica de las soluciones de x−2y+3z=0, x+y+z=0.','Restamos la segunda a la primera: −3y+2z=0. Si y=2t, z=3t; x=−5t. Entonces S=span{(−5,2,3)}, dimensión 1; recta por el origen.')
A=M([[1,2],[2,4]]);e(p,'2','Diagonalizar '+m(A)+' y hallar A¹⁰⁰.',eigen(A,100)+'\n\nTambién A²=5A, luego A¹⁰⁰=5⁹⁹A (forma exacta compacta).')
A=M([[1,-2,3],[-3,1,2],[3,2,-1]])
e(p,'3','Obtener determinante, adjunta e inversa de '+m(A)+'.',det(A)+'\n\nCofactores: '+m(A.cofactor_matrix())+'. Adjunta (transpuesta de cofactores): '+m(A.adjugate())+'. A⁻¹=Adj(A)/det(A)='+m(A.inv())+'. Se verifica A·Adj(A)=det(A)I.')
V=M([[1,1,1],[0,1,1],[1,0,1]]); W=M([[3,3,4],[-3,1,-2]]); z=M([1,8,-2]); coeff=V.inv()*z
e(p,'4','T lineal envía (1,0,1),(1,1,0),(1,1,1) a (3,−3),(3,1),(4,−2). Hallar T(1,8,−2).','Los tres vectores forman una base porque det(V)='+str(V.det())+'. Resolver Vc=z da c='+vec(coeff)+'. Por linealidad T(z)=Wc='+vec(W*coeff)+'.')
# Finales 2025: ejercicios compartidos entre temas
def param2025():
    A=M([[1,5,-2],[2,9,1],[1,6,k]]);b=M([1,-1,4])
    return 'Restar 2F₁ a F₂ da −y+5z=−3; restar F₁ a F₃ da y+(k+2)z=3. Sumando: (k+7)z=0. Para infinitas soluciones **k=−7**, con rangos 2. '+solve_system(A.subs(k,-7),b)
def det2025():
    x=s.Symbol('x');A=M([[0,1,-1,0],[1,2,1,3],[0,2,0,x],[0,-4,x,-2]])
    return 'Por expansión por la primera columna, det(A)='+math(s.latex(s.factor(A.det())))+'. Es invertible exactamente cuando este polinomio no se anula: '+', '.join('x≠'+str(z) for z in s.solve(A.det(),x))+'.\n\nPara B de orden 5, det(4B⁻¹)=4⁵/det(B)=1024/6=**512/3**.'
A25=[[4,-1,3],[2,2,-1],[2,7,-6]]
span25=span(A25)+'\n\nNo es base de ℝ³ porque su rango es 2. No se requiere expresar el vector de la rama condicional.'
p='finales/2025-tema-i/README.md';exam(p,'Final integrador · 2025 · Tema I','Examen integrador de Álgebra Lineal 1401, Tema I, 2025.')
e(p,'1','Tres películas suman 17 premios: Ryan obtiene cinco veces Bastardos, Titanic el doble de Ryan más uno. Plantear y resolver.','Sean t,r,b los premios en ese orden. t−2r=1, r−5b=0, t+r+b=17. '+solve_system([[1,-2,0],[0,1,-5],[1,1,1]],[1,0,17])+' Por tanto Titanic: 11; Ryan: 5; Bastardos: 1 (según los datos del ejercicio).')
e(p,'2','Hallar k para que x+5y−2z=1, 2x+9y+z=−1, x+6y+kz=4 tenga infinitas soluciones, y parametrizar.',param2025())
e(p,'3','Condición de inversibilidad para '+m([[0,1,-1,0],[1,2,1,3],[0,2,0,s.Symbol('x')],[0,-4,s.Symbol('x'),-2]])+'; calcular det(4B⁻¹) si det B=6 y B es 5×5.',det2025())
cand=[[-5,-1,-1],[0,0,0],[1,0,-1]];u=M([1,1,-1]);v=M([1,-1,2]);e(p,'4','Completar {(1,1,−1),(1,−1,2),w} hasta una base de ℝ³: decidir para w=(−5,−1,−1), (0,0,0), (1,0,−1).','Probamos el determinante de las columnas: '+ '; '.join(f'{vec(w)} → {M.hstack(u,v,M(w)).det()}: {"sí" if M.hstack(u,v,M(w)).det()!=0 else "no"}' for w in cand)+'. Un determinante no nulo equivale a tres vectores LI.')
p='finales/2025-tema-ii/README.md';exam(p,'Final integrador · 2025 · Tema II','Examen integrador de Álgebra Lineal 1401, Tema II, 2025.')
e(p,'1','Encontrar a para que (−a,a,1,1) pertenezca al generado de (1,2,1,1),(1,0,1,−1),(1,0,1,0).','Toda combinación satisface primera coordenada=tercera, así −a=1 y **a=−1**. Para ese valor, el sistema de coeficientes confirma pertenencia:\n\n'+solve_system(M.hstack(*[M(x) for x in [(1,2,1,1),(1,0,1,-1),(1,0,1,0)]]),[1,-1,1,1]))
e(p,'2','Determinar si los vectores '+', '.join(map(vec,A25))+' forman base; si no, hallar base del generado.',span25)
e(p,'3','Verdadero/falso: a) x+z=2, y+2w=5 define subespacio de ℝ⁴; b) (1,1,1) está generado por (2,8,2),(1,5,1); c) '+m([[1,2,3],[5,k,3*k],[3,6,9]])+' nunca es invertible.','**a) Falso:** no contiene el origen.\n\n**b) Verdadero:** resolver 2c+d=1, 8c+5d=1; c=2, d=−3. Verificación: '+math(r'2(2,8,2)-3(1,5,1)=(1,1,1)')+'.\n\n**c) Verdadero:** tercera fila triple de la primera para todo k, rango menor que 3.')
A=M([[6,-3],[2,1]]);e(p,'4','Diagonalizar '+m(A)+' y calcular A¹⁰.',eigen(A,10))
p='finales/2025-tema-iii/README.md';exam(p,'Final integrador · 2025 · Tema III','Examen integrador de Álgebra Lineal 1401, Tema III, 2025.')
e(p,'1','Determinar k para que x+5y−2z=1, 2x+9y+z=−1, x+6y+kz=4 sea SCI; resolver.',param2025())
e(p,'2','Encontrar dominio de inversibilidad de '+m([[0,1,-1,0],[1,2,1,3],[0,2,0,s.Symbol('x')],[0,-4,s.Symbol('x'),-2]])+'; calcular det(4B⁻¹) con B de orden 5 y det B=6.',det2025())
e(p,'3','Decidir si '+', '.join(map(vec,A25))+' es una base y hallar el generado.',span25)
e(p,'4','Hallar los autoespacios, diagonalizar '+m(A)+' y calcular A¹⁰.',eigen(A,10))
# Modelos anteriores: Matemática II (incluyen congruencias e inducción).
p='parciales/2023-tema-1/README.md';exam(p,'Matemática II · Primer parcial · 2023 · Tema 1','Primer parcial Matemática II 755, Tema 1, 2023. Incluye contenidos que no pertenecen estrictamente a Álgebra Lineal.')
A=M([[0,0,1],[0,1,1],[1,1,1]])
e(p,'1','Invertir '+m(A)+' mediante Gauss–Jordan y calcular det por la primera columna.',inv(A)+'\n\nExpandiendo por la primera columna queda el menor de (3,1): det[[0,1],[1,1]]=−1. det A=−1.')
e(p,'2','Clasificar según α: 2x+2y+αz=1, 2x+αy+8z=3; dar solución de los casos posibles.','F₂−F₁ da (α−2)y+(8−α)z=2. Es imposible anular ambos coeficientes simultáneamente (α no puede ser 2 y 8 a la vez). Rango siempre 2, con 3 incógnitas: **SCI para todo α**, nunca SI ni SCD. Para α=2: '+solve_system([[2,2,2],[2,2,8]],[1,3])+' Geométricamente una recta.')
e(p,'3','A de orden 3 satisface F₁+F₂=F₃. Decidir compatibilidad para b=(1,2,4) e inversibilidad.','La tercera ecuación tiene la misma izquierda que la suma de las dos primeras, pero 1+2≠4. SI. Las filas son LD: det A=0, no invertible.')
e(p,'4','Resolver 18x≡30 (mód 42).','mcd(18,42)=6 divide 30. Dividiendo: 3x≡5 (mód 7); inverso de 3 es 5, entonces x≡4 (mód 7). Módulo 42: 4,11,18,25,32,39. Cada residuo satisface la congruencia.')
e(p,'5','Demostrar por inducción la divisibilidad por 11 de 3^(2n+2)+2^(6n+1).','Base n=0: 9+2=11 (si ℕ empieza en 1, también vale). Hipótesis Sₙ divisible por 11. Sₙ₊₁=9·3^(2n+2)+64·2^(6n+1)=9Sₙ+55·2^(6n+1), ambos múltiplos de 11. Concluye por inducción.')
p='parciales/2023-tema-2/README.md';exam(p,'Matemática II · Primer parcial · 2023 · Tema 2','Primer parcial Matemática II 755, Tema 2, 2023.')
A=M([[2,-1,0],[-1,2,-1],[0,-1,2]])
e(p,'1','Invertir '+m(A)+' y calcular el determinante.',inv(A)+'\n\n'+det(A))
e(p,'2','Clasificar el sistema x−2y+4z=α; 2x+3y−z=β; 3x+y+3z=γ.','La tercera fila es suma de las dos primeras. Si γ≠α+β, SI; si γ=α+β, SCI porque las dos primeras filas son LI. SCD imposible. Ejemplo (1,2,3): '+solve_system([[1,-2,4],[2,3,-1],[3,1,3]],[1,2,3])+' Es recta.')
e(p,'3','Si F₁−F₂=F₃, decidir compatibilidad de Ax=(3,2,−1)ᵀ e inversibilidad.','3−2=1≠−1, SI. Filas LD, det A=0, no invertible.')
e(p,'4','Resolver 6x≡3 (mód 21).','mcd=3. Reducimos a 2x≡1 (mód 7); x≡4 (mód 7). Módulo 21: **4,11,18**.')
e(p,'5','Probar por inducción '+math(r'\sum_{k=0}^n(3+5k)=\frac{(n+1)(6+5n)}2')+'.','**Base:** n=0: 3=3. **Paso inductivo:** suponemos la identidad para n y sumamos '+math(r'3+5(n+1)')+'. Entonces\n\n'+math(r'\frac{(n+1)(6+5n)+2(8+5n)}2=\frac{(n+2)(11+5n)}2')+'.\n\nComo 11+5n=6+5(n+1), obtenemos la identidad para n+1. Por inducción, vale para todo n natural.')
p='parciales/2023-segundo-cuatrimestre/README.md';exam(p,'Matemática II · Primer parcial · 2.º cuatrimestre 2023','Primer parcial Matemática II 755, segundo cuatrimestre 2023.')
A=M([[0,0,0,1],[0,0,2,1],[0,3,1,1],[4,1,1,1]])
e(p,'1','Invertir '+m(A)+' con Gauss–Jordan y hallar determinante.',inv(A)+'\n\n'+det(A))
e(p,'2','Estudiar los planos x+2y+αz=1 y 2x+αy+βz=3: intersección recta o paralelismo; dar dos puntos para un caso secante.','Normales proporcionales solo cuando (2,α,β)=2(1,2,α), es decir α=4, β=8. Los términos 1 y 3 no guardan la proporción 2: planos paralelos distintos. Para cualquier otro par son secantes. Tomamos α=β=0: x+2y=1, 2x=3, luego x=3/2, y=−1/4 y z libre. Puntos (3/2,−1/4,0) y (3/2,−1/4,1).')
e(p,'3','Si F₁−2F₂=F₃ en A de orden 3, demostrar que no existe B de 3×2 con AB='+m([[2,4],[-1,2],[5,7]])+'.','Multiplicar por B preserva la dependencia de las filas: (2,4)−2(−1,2)=(4,0), distinto de (5,7). Contradicción.')
e(p,'4','Encontrar el mínimo natural n con 26 | (20n−8) y 29 | (17n−5).','Primera: 10n≡4 (mód 13); inverso 4, n≡3. Segunda: inverso de 17 es 12 (17·12≡1), n≡2 (mód 29). Escribir n=3+13t, entonces 13t≡−1 (mód 29), t≡20 (mód 29). n=263. Comprobación: 20·263−8=5252=26·202; 17·263−5=4466=29·154. Mínimo residuo no negativo módulo 377.')
e(p,'5','Probar por inducción que 7 divide 3^(2n+2)−2^(n+1).','Base n=0: 9−2=7. Si Sₙ es múltiplo de 7, Sₙ₊₁=9·3^(2n+2)−2·2^(n+1)=9Sₙ+7·2^(n+1). Por inducción.')
# UNIDAD 2
p='unidad-2/README.md';doc(p,'Unidad 2 · Matrices','Guía de problemas 2026, ejercicios 2.1–2.12.')
sec(p,'Lo que hay que saber','El producto AB está definido cuando columnas de A = filas de B. Las matrices se suman solo si tienen igual tamaño. En general AB≠BA. La inversa se obtiene reduciendo [A|I].')
sec(p,'Problemas básicos','')
e(p,'2.1','A,B de 4×5, C de 5×2, D de 4×2, E de 5×4: determinar tamaños de las operaciones.','1. BA: no (5≠4). 2. AC+D: sí, 4×2. 3. AE+B: no, AE es 4×4. 4. AB+B: no, AB indefinido. 5. E(A+B): sí, 5×5. 6. E(AC): sí, 5×2.')
A=M([[3,0],[-1,2],[1,1]]); B=M([[4,-1],[0,2]]);C=M([[1,4,2],[3,1,5]]);D=M([[1,5,2],[-1,0,1],[3,2,4]]);E=M([[6,1,3],[-1,1,2],[4,1,3]])
e(p,'2.2','A='+m(A)+', B='+m(B)+', C='+m(C)+', D='+m(D)+', E='+m(E)+'. Realizar las seis operaciones pedidas.','En el producto, cada entrada es el producto escalar de una fila por una columna. Por ejemplo (AB)₁₁=3·4+0·0=12.\n\n'+'\n\n'.join(f'**{i+1}. {label} =** '+m(z) for i,(label,z) in enumerate([('AB',A*B),('D+E',D+E),('D−E',D-E),('DE',D*E),('ED',E*D),('−7B',-7*B)])))
e(p,'2.3','Con las mismas matrices, evaluar las expresiones avanzadas.','a) 3C−D indefinida (2×3 vs 3×3).\n\n b) (3E)D='+m(3*E*D)+'.\n\n c) (AB)C='+m(A*B*C)+'.\n\n d) A(BC)='+m(A*(B*C))+', coincide por asociatividad.\n\n e) (4B)C+2B indefinida (2×3 vs 2×2).\n\n f) D+E²='+m(D+E**2)+'.')
A=M([[3,-2,7],[6,5,4],[0,4,9]]);B=M([[6,-2,4],[0,1,3],[7,7,5]])
e(p,'2.4','Con A='+m(A)+' y B='+m(B)+', calcular solamente las filas/columnas señaladas.','Multiplicar solo la fila izquierda o la columna derecha correspondiente.\n\n'+'\n\n'.join(f'**{chr(97+i)}. {label}:** '+m(z) for i,(label,z) in enumerate([('Fila 1 AB',A[0,:]*B),('Fila 3 AB',A[2,:]*B),('Columna 2 AB',A*B[:,1]),('Columna 1 BA',B*A[:,0]),('Fila 3 AA',A[2,:]*A),('Columna 3 AA',A*A[:,2])])))
e(p,'2.5','Encontrar las inversas de A='+m([[1,2],[2,5]])+', B='+m([[1,2],[2,a]])+', C='+m([[1,2,3],[2,5,7],[-2,-4,-5]])+' y D='+m([[1,3,-5,7],[0,1,2,-3],[0,0,1,2],[0,0,0,1]])+'.','**A.** '+inv([[1,2],[2,5]])+'\n\n**B.** det=a−4. Si a≠4, B⁻¹='+m(M([[1,2],[2,a]]).inv())+'; si a=4, singular.\n\n**C.** '+inv([[1,2,3],[2,5,7],[-2,-4,-5]])+'\n\n**D.** '+inv([[1,3,-5,7],[0,1,2,-3],[0,0,1,2],[0,0,0,1]]))
sec(p,'Problemas avanzados','')
e(p,'2.6','Resolver '+m([[s.Symbol('a')-s.Symbol('b'),s.Symbol('b')+s.Symbol('c')],[3*s.Symbol('d')+s.Symbol('c'),2*s.Symbol('a')-4*s.Symbol('d')]])+'='+m([[8,1],[7,6]])+'.','Igualar entrada por entrada en el orden a,b,c,d. '+solve_system([[1,-1,0,0],[0,1,1,0],[0,0,1,3],[2,0,0,-4]],[8,1,7,6]))
e(p,'2.7','Resolver 3'+m([[s.Symbol('a'),s.Symbol('b')],[s.Symbol('c'),s.Symbol('d')]])+'='+m([[s.Symbol('a'),6],[-1,-s.Symbol('d')]])+'+'+m([[4,s.Symbol('a')+s.Symbol('b')],[s.Symbol('c')+s.Symbol('d')-1,2*s.Symbol('d')+3]])+'.','Igualando entradas: 2a=4; 2b−a=6; 2c−d=−2; 2d=3. '+solve_system([[2,0,0,0],[-1,2,0,0],[0,0,2,-1],[0,0,0,2]],[4,6,-2,3]))
A=M([[2,-1,4],[3,1,2]]);B=M([[2,0],[1,4],[-1,6]])
e(p,'2.8','Despejar X en 2X−5A=5X+Bᵀ, con A='+m(A)+' y B='+m(B)+'.','−3X=5A+Bᵀ; X=−(5A+Bᵀ)/3='+m(-(5*A+B.T)/3)+'.')
e(p,'2.9','Hallar a y b para que '+m([[2,-1],[a,s.Symbol('b')]])+' sea idempotente.','Igualar A²=A: 4−a=2 → a=2; −2−b=−1 → b=−1. Las dos ecuaciones restantes se cumplen. A²=A='+m([[2,-1],[2,-1]])+'.')
A=M([[-1,3,5],[1,-3,-5],[-1,3,5]]);B=M([[-1,-1,-1],[0,1,0],[0,0,1]]);D=M([[-1,0],[0,4]]);E=M([[0,5],[7,0]])
e(p,'2.10','Justificar cuatro afirmaciones sobre matrices idempotentes, involutivas, producto no nulo y conmutatividad.','a) '+m(A)+' tiene A²='+m(A**2)+': '+('V' if A**2==A else 'F')+'.\n\n b) '+m(B)+' cumple B²='+m(B**2)+': V.\n\n c) F: diag(1,0)·diag(0,1)=0, ambas no nulas.\n\n d) F: AB='+m(D*E)+' vs BA='+m(E*D)+'.')
e(p,'2.11','Demostrar las siete identidades de tipos matriciales.','a) (A+Aᵀ)ᵀ=Aᵀ+A=A+Aᵀ.\n\n b) A²=I implica A⁻¹=A.\n\n c) (A−Aᵀ)ᵀ=Aᵀ−A=−(A−Aᵀ).\n\n d) (AAᵀ)ᵀ=AAᵀ.\n\n e) (A−I)²=A²−2A+I=I−A.\n\n f) (AB)²=ABAB=A²B²=AB usando AB=BA.\n\n g) (I−A)(I+A)=I−A²=0 si y solo si A²=I.')
e(p,'2.12','Desarrollar (A+B)²; estudiar el caso conmutativo.','a) A²+AB+BA+B². b) Si AB=BA, resulta A²+2AB+B². c) La diferencia es BA−AB, entonces la desigualdad se cumple exactamente cuando AB≠BA.')
# UNIDAD 3
p='unidad-3/README.md';doc(p,'Unidad 3 · Determinantes','Guía 2026, ejercicios 3.1–3.10.')
sec(p,'Lo que hay que saber','det(AB)=det A·det B; det(Aᵀ)=det A; det(cA)=cⁿdet A; det(A⁻¹)=1/det A; A invertible ⇔ det A≠0. Cambiar dos filas invierte signo y sumar un múltiplo de otra fila conserva el determinante.')
sec(p,'Problemas básicos','')
mats=[[[3,-1],[2,5]],[[0,4],[-3,2]],[[2,1,2],[0,3,-1],[4,1,1]],[[2,4,3],[-1,3,1],[4,1,2]],[[1,1,-2,4],[0,1,1,3],[2,2,-4,8],[3,4,2,-1]],[[-1,1,2,1],[0,3,2,-1],[1,4,2,1],[3,1,3,2]]]
e(p,'3.1','Calcular los seis determinantes mediante expansión y propiedades.','\n\n'.join(f'**{chr(97+i)}.** '+m(A)+' → '+det(A) for i,A in enumerate(mats)))
e(p,'3.2','Matrices de orden 3, det A=2 y det B=4: calcular cuatro determinantes.','a) det(3B⁻¹)=27/4. b) det(−2AᵀB)=−8·2·4=−64. c) det((3Bᵀ)⁻¹)=1/(27·4)=1/108. d) det(B⁻¹(Aᵀ)⁻¹)=1/(4·2)=1/8.')
A=M([[1,-1,2],[3,1,4],[0,-2,5]]);B=M([[2,-2,3],[a,-1,4],[2,a,-2]])
e(p,'3.3','Hallar α si det(AB)=−96 con A='+m(A)+' y B='+m(B)+'.','det A='+str(A.det())+', det B='+math(s.latex(s.expand(B.det())))+'. Resolver det A·det B=−96: '+str(s.solve(A.det()*B.det()+96,a))+'.')
A=M([[-a,2],[2*a,5]]);B=M([[-1,a],[0,-2]])
e(p,'3.4','Hallar α si det(A+B)=0, A='+m(A)+', B='+m(B)+'.','A+B='+m(A+B)+', det='+math(s.latex(s.factor((A+B).det())))+'. La ecuación tiene soluciones reales: '+str(s.solve((A+B).det(),a))+'. Si la lista es vacía, el discriminante es negativo; no existe α real.')
A=M([[1,2,3],[0,-1,0],[2,3,4]])
e(p,'3.5','A='+m(A)+', det B=4; si det(A⁻¹·2B·Cᵀ)=−48, hallar det C.','det A='+str(A.det())+'. Por propiedades −48=(1/'+str(A.det())+')·2³·4·det C. Entonces det C='+str(Q(-48)*A.det()/32)+'.')
sec(p,'Problemas avanzados','')
e(p,'3.6','A de orden 3 tiene det A=−10. Evaluar los tres reordenamientos de filas/columnas de la guía.','a) Transponer A y multiplicar primera columna por 2: −20. b) Orden original de filas (1,2,3) pasa a (3,1,2), permutación par; después F₃←F₃+2F₂: −10. c) Intercambiar las dos primeras filas invierte el signo y multiplicar tercera por −2 da 10·(−2)=−20; sumar la segunda a la tercera no cambia el resultado.')
e(p,'3.7','Justificar V/F de las propiedades propuestas.','a) F: A=B=I₂, det(2I₂)=4≠2. b) F: invertible exige det≠0. c) V: (AB)⁻¹=B⁻¹A⁻¹. d) V: det(AAᵀ)=(det A)². e) V: det(A⁻¹)=1/det(A), así que 1/det(A⁻¹)=det(A) (para A invertible). f) F: I₂ y diag(2,1/2) tienen det 1. g) F: I y −I suman cero. h) F: α=0. i) F: A=I, B=diag(2,1/2). j) V: producto 1 implica ambos determinantes no nulos.')
A=M([[-a,a-1,a+1],[1,2,3],[2-a,a+3,a+7]])
e(p,'3.8','Cuándo es singular la matriz '+m(A)+'?','F₃=F₁+2F₂ para todo α. Luego det A=0, singular para **todo α real**.')
def classify(A,b,sym):
    A=M(A);b=M(b);d=s.factor(A.det()); roots=s.solve(d,sym);out='det A='+math(s.latex(d))+'. SCD fuera de '+str(roots)+'.'
    for val in roots:
        out+='\n\nPara '+str(sym)+'='+str(val)+': '+solve_system(A.subs(sym,val),b.subs(sym,val))
    return out
A=M([[1,1,1],[2,k,1],[3,1,k]]);b=M([1,2,k+2])
e(p,'3.9','Clasificar por k el sistema A='+m(A)+', b='+m(b)+'.',classify(A,b,k))
A=M([[1,1,1],[1,k,1],[1,1,k**2]]);b=M([1,1,k])
e(p,'3.10','Clasificar por k el sistema opcional A='+m(A)+', b='+m(b)+'.',classify(A,b,k))
# UNIDAD 4
p='unidad-4/README.md';doc(p,'Unidad 4 · Vectores, rectas y planos','Guía 2026, ejercicios 4.1–4.26.')
sec(p,'Lo que hay que saber','- Norma: ||v||=√(v·v). Ortogonalidad: u·v=0. Paralelismo de vectores no nulos: uno es múltiplo del otro.\n- Recta: P+t·v, v≠0. Plano: n·(X−P)=0, n≠0.\n- En ℝ³ dos rectas no paralelas pueden ser alabeadas; resolver las tres coordenadas.')
def line(P,v):
    P=M(P);v=M(v);n=len(P);t=s.Symbol('t');expr=P+t*v
    out='Vectorial: '+vec(P)+'+t'+vec(v)+'. Paramétricas: '+', '.join(f'{x}={s.expand(y)}' for x,y in zip('xyz',expr))+'.'
    if n==2:
        normal=M([v[1],-v[0]])
        out+=' Implícita: '+str(normal.dot(M(s.symbols('x y'))))+'='+str(normal.dot(P))+'.'
    return out
def plane(P,n):
    P=M(P);n=M(n);b=n.dot(P);B=M(1,3,list(n)).nullspace()
    return 'Normal '+vec(n)+', ecuación '+str(n.dot(M(s.symbols('x y z'))))+'='+str(b)+'. Vectorial: '+vec(P)+'+u'+vec(B[0])+'+v'+vec(B[1])+'.'
def line_inter(P,v,Q,w):
    P=M(P);v=M(v);Q=M(Q);w=M(w);A=M.hstack(v,-w);b=Q-P
    if A.rank()!=A.row_join(b).rank():return 'Sin intersección: '+('paralelas distintas' if A.rank()==1 else 'alabeadas (si están en ℝ³)')+'.'
    if A.rank()==1:return 'Coincidentes: '+line(P,v)
    sol=A.gauss_jordan_solve(b)[0];X=P+sol[0]*v;return 'Igualando coordenadas, parámetros '+vec(sol)+'. Secantes: punto '+vec(X)+'.'
def line_plane(P,v,n,b):
    P=M(P);v=M(v);n=M(n);c=n.dot(v);d=b-n.dot(P)
    if c==0:return 'El parámetro se cancela: '+('la recta está contenida en el plano' if d==0 else 'recta paralela sin intersección')+'.'
    t=d/c;return f'Sustituimos en el plano: {c}t={d}; t={t}. Punto '+vec(P+t*v)+'.'
sec(p,'Problemas básicos','')
e(p,'4.1','Graficar u=(2,3), v=(4,−1), w=(−3,2), sumar u+v y calcular 2u−w.','Por componentes: u+v=(6,2), 2u−w=(7,4). El paralelogramo tiene vértices O,u,v,u+v.\n\n![Vectores y regla del paralelogramo](img/4-1-vectores.png)')
e(p,'4.2','Obtener la norma de (−4,4), (1,√3), (6,−8).','Por raíz de suma de cuadrados: √32=4√2, √4=2, √100=10.')
a0=M([-2,5]);b0=M([2,-8]);e(p,'4.3','Para a=(−2,5), b=(2,−8), calcular (2/5)a, 3(a+b) y ||4a−3b||.','1. '+vec(Q(2,5)*a0)+'. 2. '+vec(3*(a0+b0))+'. 3. 4a−3b='+vec(4*a0-3*b0)+'; norma '+str((4*a0-3*b0).norm())+'.')
e(p,'4.4','Probar que (3/5,4/5) es unitario.','||v||²=9/25+16/25=1; por tanto ||v||=1.')
e(p,'4.5','Clasificar tres pares de vectores: (3,5)/(−6,−10), (−2,9)/(6,10), (7,0)/(0,−23).','1. v=−2u: paralelos antiparalelos. 2. u·v=78≠0 y determinante −74≠0: ninguno. 3. u·v=0: ortogonales.\n\n![Pares de vectores](img/4-5-pares.png)')
e(p,'4.6','Decidir pertenencia de los seis puntos dados a sus rectas.','1. x impone λ=−2, da y=9≠1: no. 2. (5/2,−5/2) da α=−1/2 en ambas: sí. 3. (0,3) satisface 2x+y=3: sí. 4. (1,−2) da 10≠−2: no. 5. (−6,7): t=−2 en ambas: sí. 6. (−1,2): x impone t=7/2, y impone t=3: no.')
line7=[((0,0),(2,-1)),((0,-2),(2,1)),((1,-2),(2,1)),((1,-1),(2,3)),((2,-3),(1,0)),((2,-3),(-2,4)),((5,0),(0,1)),((3,2),(7,5)),((2,-1),(1,0)),((2,-1),(3,1)),((3,1),(0,1)),((0,0),(3,2)),((-2,3),(4,1))]
e(p,'4.7','Obtener las tres representaciones de las trece rectas de la guía.','\n\n'.join(f'**{i+1}.** '+line(P,v) for i,(P,v) in enumerate(line7)))
pairs=[((-7,3,1),(2,0,4)),((-1,-1,-1),(2,0,2))]
e(p,'4.8','Hallar un vector normal a ambos vectores en cada par.','\n\n'.join(f'**{i+1}.** u={vec(u)}, v={vec(v)}: u×v={vec(M(u).cross(M(v)))}; el producto escalar con ambos es 0.' for i,(u,v) in enumerate(pairs)))
e(p,'4.9','Rectas espaciales: a) punto (1,2,−1) y dirección (2,−1,3); b) origen y dirección (2,3,−4); c) por (1,5,1) y (−4,2,3). Verificar P=(1,1,1), Q=(5,0,5) en a).','1a) '+line((1,2,-1),(2,-1,3))+'\n\n1b) '+line((0,0,0),(2,3,-4))+'\n\n1c) '+line((1,5,1),(-5,-3,2))+'\n\n2. P no: x impone t=0 y y debería ser 2. Q sí, t=2. 3. O y (2,3,−4), con t=0,1.')
e(p,'4.10','Obtener los planos indicados por (P,n): ((1,2,−1),(−1,2,3)); ((1,1,−1),(1,1,0)); ((2,−1,0),(1,0,−1)).','a) '+plane((1,2,-1),(-1,2,3))+'\n\nb) '+plane((1,1,-1),(1,1,0))+'\n\nc) '+plane((2,-1,0),(1,0,-1))+'\n\nDos puntos de a): (1,2,−1) y (0,0,0). El origen sí pertenece; (1,1,1) da −1+2+3=4≠0, no.')
triples=[((-2,1,1),(0,2,3),(1,0,-1)),((3,2,1),(2,1,-1),(-1,3,2))]
e(p,'4.11','Encontrar el plano que contiene cada terna de puntos.','\n\n'.join(f'**{i+1}.** P={vec(P)}, Q={vec(Q)}, R={vec(R)}; n=(Q−P)×(R−P). '+plane(P,(M(Q)-M(P)).cross(M(R)-M(P))) for i,(P,Q,R) in enumerate(triples)))
e(p,'4.12','Obtener las rectas de intersección de los pares de planos.','1. −2x+3y+7z=−2, x+2y−3z=−5. '+solve_system([[-2,3,7],[1,2,-3]],[-2,-5])+' Además, '+line((-Q(11,7),-Q(12,7),0),(Q(23,7),-Q(1,7),1))+'\n\n2. 3x−5y+2z=0, z=0. '+line((0,0,0),(5,3,0)))
sec(p,'Problemas avanzados','')
e(p,'4.13','Clasificar las diez expresiones como vectores o escalares.','1 vector; 2 escalar; 3 vector; 4 escalar; 5 escalar; 6 vector; 7 escalar; 8 escalar; 9 escalar; 10 vector (β≠0).')
e(p,'4.14','Escribir (5,−4) como combinación de (4,1) y (1,2).',solve_system([[4,1],[1,2]],[5,-4]))
e(p,'4.15','Despejar x si 3a−5b+2x=0, a=(−3,1), b=(−2,5).','x=(5b−3a)/2='+vec((5*M([-2,5])-3*M([-3,1]))/2)+'.')
e(p,'4.16','Obtener t para que (t,t+1) tenga norma √5.','t²+(t+1)²=5 → 2t²+2t−4=0 → (t+2)(t−1)=0. **t=−2 o 1**.')
e(p,'4.17','Vector de norma 4 con dirección y sentido de (−6,8).','||a||=10; 4a/10=(−12/5,16/5).')
e(p,'4.18','Para u=(−3,6), v=(2,α), hallar α por ortogonalidad y paralelismo.','Ortogonalidad: −6+6α=0 → α=1. Paralelismo: det columnas=−3α−12=0 → α=−4.')
e(p,'4.19','Para u=(1,α), v=(2,β), describir los pares ortogonales y paralelos.','Ortogonales: 2+αβ=0, α≠0, β=−2/α. Paralelos: β=2α, α libre.')
lines20=[((2,1),(3,2),(1,2),(1,-1)),((0,2),(4,2),(1,6),(1,-3)),((0,4),(1,0),(1,2),(1,1))]
lines21=lines20+[((4,0),(2,1),(4,0),(2,1)),((0,5),(1,-3),(1,1),(-1,3))]
for n,items in [('4.20',lines20),('4.21',lines21)]:
    e(p,n,'Calcular las intersecciones de las rectas y clasificarlas.','\n\n'.join(f'**{i+1}.** '+line(P,v)+' / '+line(Q,w)+' '+line_inter(P,v,Q,w) for i,(P,v,Q,w) in enumerate(items)))
e(p,'4.22','Verificar que (4,5,0) no pertenece al generado de (1,2,−3), (5,7,1), (6,9,−2).',solve_system(M.hstack(M([1,2,-3]),M([5,7,1]),M([6,9,-2])),[4,5,0]))
e(p,'4.23','Resolver c₁(2,7,8)+c₂(1,−1,3)+c₃(3,6,11)=0.',solve_system(M.hstack(M([2,7,8]),M([1,-1,3]),M([3,6,11])),[0,0,0]))
e(p,'4.24','Demostrar identidad del paralelogramo, polarización e identidad de Lagrange.','1. Expandir ||u±v||²=||u||²±2u·v+||v||²; al sumar se cancelan los términos mixtos.\n\n2. Restar las expansiones: diferencia 4u·v.\n\n3. Expandir Σᵢ<ⱼ(uᵢvⱼ−uⱼvᵢ)²; da Σuᵢ²Σvⱼ²−(Σuᵢvᵢ)², que en ℝ³ es ||u×v||².')
u=M([-1,4,7]);v=M([6,-7,3]);w=M([4,0,1]);e(p,'4.25','Demostrar el producto mixto como determinante y evaluarlo para u=(−1,4,7), v=(6,−7,3), w=(4,0,1).','Expandiendo el determinante por la fila u quedan las tres componentes de v×w multiplicadas por u, igual al producto escalar. v×w='+vec(v.cross(w))+', u·(v×w)='+str(u.dot(v.cross(w)))+'.')
l2=[((2,1),(3,2),(0,9),(1,-4)),((5,0),(2,1),(2,-1),(2,1)),((0,-3),(1,2),(0,-3),(1,2))]
l3=[((2,1,3),(1,2,-1),(2,1,3),(-1,3,1)),((1,-3,0),(2,-1,4),(2,5,-1),(-4,2,-8)),((3,0,1),(-1,2,4),(2,2,5),(1,-2,-4)),((1,0,2),(1,-1,3),(0,2,1),(2,1,0))]
P=M([1,0,3]);n=(M([2,-1,1])-P).cross(M([0,2,4])-P); n3=M([1,2,0]).cross(M([0,3,1]))
pp=[([[2,3,-1],[1,-2,4]],[-3,5]),([list(n),[4,6,-2]],[n.dot(P),12]),([[2,-1,3],list(n3)],[4,n3.dot(M([2,0,0]))])]
lp=[((1,-1,0),(1,2,3),(2,-1,1),5),((2,1,0),(3,-1,2),(1,5,1),4),((2,0,-1),(2,1,-3),(1,-5,-1),3)]
p3=[([[1,-2,1],[2,-4,2],[-1,2,-1]],[3,6,-3]),([[2,1,-3],[4,2,-6],[-2,-1,3]],[4,12,5]),([[1,3,-1],[2,6,-2],[3,-1,2]],[2,4,5]),([[1,-1,1],[2,1,-1],[1,2,2]],[2,1,9]),([[1,1,1],[2,2,2],[-3,-3,-3]],[1,4,9])]
e(p,'4.26','Clasificar y resolver los cinco bloques de intersecciones.','**Rectas en ℝ²**\n\n'+'\n\n'.join(f'{i+1}. '+line_inter(P,v,Q,w) for i,(P,v,Q,w) in enumerate(l2))+'\n\n**Rectas en ℝ³**\n\n'+'\n\n'.join(f'{i+1}. '+line_inter(P,v,Q,w) for i,(P,v,Q,w) in enumerate(l3))+'\n\n**Dos planos**\n\n'+'\n\n'.join(f'{i+1}. '+syscase(A,b) for i,(A,b) in enumerate(pp))+'\n\n**Recta y plano**\n\n'+'\n\n'.join(f'{i+1}. '+line_plane(P,v,n,b) for i,(P,v,n,b) in enumerate(lp))+'\n\n**Tres planos**\n\n'+'\n\n'.join(f'{i+1}. '+syscase(A,b) for i,(A,b) in enumerate(p3)))
# UNIDAD 5
p='unidad-5/README.md';doc(p,'Unidad 5 · Espacios vectoriales','Guía 2026, ejercicios 5.1–5.39.')
sec(p,'Lo que hay que saber','Subespacio: contiene el cero y es cerrado por combinaciones lineales. Una base es LI y genera el espacio. Para una matriz con los vectores como columnas, elegí las columnas pivote de la matriz original. La dimensión del núcleo es n−rango.')
sec(p,'Espacios y subespacios','')
u=M([2,0,-1,3]);v=M([5,4,7,-1]);w=M([6,2,0,9])
e(p,'5.1','Dados u='+vec(u)+', v='+vec(v)+', w='+vec(w)+', realizar seis operaciones.', '\n\n'.join(f'**{chr(97+i)}.** {label}={vec(z)}' for i,(label,z) in enumerate([('u−v',u-v),('7v+3w',7*v+3*w),('−w+v',-w+v),('3(u−7v)',3*(u-7*v)),('−3v−8w',-3*v-8*w),('2v−(u+w)',2*v-(u+w))])))
e(p,'5.2','Despejar x si 2u−v+x=7x+w.','6x=2u−v−w → x='+vec((2*u-v-w)/6)+'.')
e(p,'5.3','Expresar (0,5,6,−3) en términos de (−1,3,2,0),(2,0,4,−1),(7,1,1,4),(6,3,1,2).',solve_system(M.hstack(*map(M,[(-1,3,2,0),(2,0,4,-1),(7,1,1,4),(6,3,1,2)])),[0,5,6,-3]))
e(p,'5.4','Justificar que (1,0,1,0) no está generado por (1,0,−2,1),(2,0,1,2),(1,−2,2,3).',solve_system(M.hstack(*map(M,[(1,0,-2,1),(2,0,1,2),(1,-2,2,3)])),[1,0,1,0]))
e(p,'5.5','Decidir si los siete conjuntos con sus operaciones indicadas son espacios vectoriales.','1. No: multiplicar por 0 a (1,1,1) da (0,1,1), distinto de 0. 2. No: (1,0) pertenece pero −(1,0) no. 3. Sí: span{(1,…,1)}. 4. No: el cero aditivo es (−1,−1), pero 0·v=(0,0). 5. No: matrices con fuera de diagonal 1 no contienen la nula. 6. Sí: matrices diagonales generadas por E₁₁,E₂₂. 7. Sí: se parametrizan linealmente por a,b como a[[1,1],[1,0]]+b[[0,1],[1,1]].')
e(p,'5.6','Subespacios de ℝ³: (a,0,0), (a,1,1), b=a+c y b=a+c+1.','1. Sí: generado por (1,0,0). 2. No: no contiene 0. 3. Sí: núcleo de a−b+c=0, generado por (1,1,0),(0,1,1). 4. No: el origen no satisface la ecuación.')
e(p,'5.7','Subespacios de M₂₂: entradas enteras, traza nula, determinante nulo.','1. No: E₁₁ pertenece pero 1/2E₁₁ no. 2. Sí: kernel de la traza, a+d=0. 3. No: diag(1,0) y diag(0,1) son singulares, su suma es I₂, no singular.')
def combinations(vectors,targets):
    A=M.hstack(*map(M,vectors))
    return 'Matriz de columnas '+m(A)+'.\n\n'+'\n\n'.join(f'**{i+1}. Objetivo {vec(b)}.** '+solve_system(A,b) for i,b in enumerate(targets))
e(p,'5.8','Decidir si (3,3,3),(4,2,6),(1,5,6),(0,0,0) son combinaciones de (1,−1,3),(2,4,0).',combinations([(1,-1,3),(2,4,0)],[(3,3,3),(4,2,6),(1,5,6),(0,0,0)]))
e(p,'5.9','Expresar (5,9,5),(2,0,6),(0,0,0),(2,2,3) como combinación de (2,1,4),(1,−1,3),(3,2,5), si es posible.',combinations([(2,1,4),(1,-1,3),(3,2,5)],[(5,9,5),(2,0,6),(0,0,0),(2,2,3)]))
e(p,'5.10','Estudiar combinaciones de A=[[1,2],[−1,3]], B=[[0,1],[2,4]], C=[[4,−2],[0,−2]].','Identificamos matrices con vectores de ℝ⁴ leyendo por filas. '+combinations([(1,2,-1,3),(0,1,2,4),(4,-2,0,-2)],[(6,3,0,8),(-1,7,5,1),(0,0,0,0),(6,-1,-8,-8)]))
sec(p,'Independencia lineal','')
e(p,'5.11','Explicar por inspección la dependencia de los tres conjuntos.','1. (−3,−6)=−3(1,2). 2. Tres vectores en ℝ² superan la dimensión. 3. La segunda matriz es la opuesta de la primera.')
def independence(items):
    out=[]
    for i,vs in enumerate(items):
        A=M.hstack(*map(M,vs));R,piv=A.rref();basis=A.nullspace()
        out.append(f'**{i+1}.** '+m(A)+' → '+m(R)+f'. Rango={len(piv)}, número de vectores={A.cols}. **'+('LI' if len(piv)==A.cols else 'LD')+'**.'+ (' Relación no trivial: coeficientes '+vec(basis[0])+'.' if basis else ''))
    return '\n\n'.join(out)
z12=[[(2,-1,4),(3,6,2),(2,10,-4)],[(3,1,1),(2,-1,5),(4,0,-3)],[(6,0,-1),(1,1,4)],[(1,3,3),(0,1,4),(5,6,3),(7,2,-1)]]
e(p,'5.12','Clasificar LI/LD los cuatro conjuntos de ℝ³.',independence(z12))
z13=[[(1,2,1,-2),(0,-2,-2,0),(0,2,3,1),(3,0,-3,6)],[(4,-4,8,0),(2,2,4,0),(6,0,0,2),(6,3,-3,0)],[(4,4,0,0),(0,0,6,6),(-5,0,5,5)],[(3,0,4,1),(6,2,-1,2),(-3,7,8,3)]]
e(p,'5.13','Clasificar LI/LD los cuatro conjuntos de ℝ⁴.',independence(z13))
z14=[z12[1],[(4,-2,0,1),(-2,1,0,1),(0,0,0,-2)],[(1,2,0,3,0,0),(2,0,0,4,0,0),(0,1,0,0,0,0)],[(1,1),(2,2)]]
e(p,'5.14','Clasificar LI/LD los conjuntos A, B, C y D, vectorizando matrices por filas.',independence(z14))
for num,items,dim in [('5.15',[[(1,0,-2),(3,1,2),(1,-1,0)],[(2,-1,4),(4,2,3),(2,7,-6)]],2),('5.16',[[(3,-6,9),(2,-4,6),(1,1,1)],[(2,-1,4),(4,2,3),(2,7,6)],[(4,6,8),(2,3,4),(-2,-3,-4)]],1)]:
    e(p,num,'Decidir si los vectores están en un mismo '+('plano' if dim==2 else 'recta')+' que pasa por el origen.','\n\n'.join(f'**{i+1}.** '+span(vs)+f' Por tanto: **{"sí" if M.hstack(*map(M,vs)).rank()<=dim else "no"}**.' for i,vs in enumerate(items)))
A=M([[a,-Q(1,2),-Q(1,2)],[-Q(1,2),a,-Q(1,2)],[-Q(1,2),Q(1,2),a]])
e(p,'5.17','Determinar α para que las columnas '+m(A)+' sean LD.','det A='+math(s.latex(s.factor(A.det())))+'. Debe anularse; α='+str(s.solve(A.det(),a))+'.')
e(p,'5.18','¿(2,14,−3,7) pertenece a span{(1,4,−5,2),(1,2,3,1)}?',combinations([(1,4,-5,2),(1,2,3,1)],[(2,14,-3,7)]))
e(p,'5.19','Hallar α para que (3,α−3,2α) pertenezca a span{(2,0,4),(1,0,2)}.','El generado es la recta de (1,0,2), así la segunda coordenada debe ser 0 y la tercera el doble de la primera. α−3=0 y 2α=6: **α=3**.')
sec(p,'Base y dimensión','')
e(p,'5.20','Explicar por dimensión por qué los cuatro conjuntos no son bases.','a) Tres vectores en ℝ²: LD. b) Dos vectores no generan ℝ³. c) Dos polinomios no generan P₂, dimensión 3. d) Cinco matrices de M₂₂, dimensión 4: LD.')
for num,items in [('5.21',[[(2,1),(3,0)],[(4,1),(-7,-8)],[(0,0),(1,3)],[(3,9),(-4,-12)]]),('5.22',[[(1,0,0),(2,2,0),(3,3,3)],[(3,1,-4),(2,5,6),(1,4,8)],[(2,-3,1),(4,1,1),(0,-7,1)],[(1,6,4),(2,4,-1),(-1,2,5)]])]:
    e(p,num,'Decidir cuáles de los conjuntos tienen rango completo y son bases.',independence(items)+'\n\nComo cada conjunto tiene exactamente la dimensión del espacio, LI equivale a ser base.')
e(p,'5.23','Probar que las cuatro matrices de la guía forman base de M₂₂.',independence([[(3,6,3,-6),(0,-1,-1,0),(0,-8,-12,-4),(1,0,-1,2)]])+' La dimensión es 4, así las cuatro LI generan M₂₂.')
def nullbasis(A):
    A=M(A);r=A.rank();B=A.nullspace();assert len(B)==A.cols-r
    return 'Matriz '+m(A)+'; reducida '+m(A.rref()[0])+f'. Rango={r}, dim núcleo={A.cols-r}. Base: '+(', '.join(vec(v) for v in B) or '∅ (solo cero)')+'.'
hom5=[[[1,1,-1],[-2,-1,2],[-1,0,1]],[[3,1,1,1],[5,-1,1,-1]],[[1,-4,3,-1],[2,-8,6,-2]],[[1,-3,1],[2,-6,2],[3,-9,3]],[[2,1,3],[1,0,5],[0,1,1]],[[1,1,1],[3,2,-2],[4,3,-1],[6,5,1]]]
for i,A in enumerate(hom5): e(p,f'5.{24+i}','Base y dimensión de las soluciones de '+eqs(A,[0]*len(A))+'.',nullbasis(A))
e(p,'5.30','Base de los cuatro subespacios geométricos.','a) '+nullbasis([[3,-2,5]])+'\n\nb) '+nullbasis([[1,-1,0]])+'\n\nc) {(2,−1,4)} (dirección de la recta).\n\nd) '+nullbasis([[1,-1,1]]))
e(p,'5.31','Dimensión de (a,b,c,0); (a,b,a−b,a+b); (a,a,a,a).','a) 3, base e₁,e₂,e₃. b) 2, base {(1,0,1,1),(0,1,−1,1)}. c) 1, base {(1,1,1,1)}.')
e(p,'5.32','Si v₁,v₂,v₃ es base, probar que v₁, v₁+v₂, v₁+v₂+v₃ también lo es.','La matriz de coordenadas de los nuevos vectores en la base anterior es triangular superior con diagonal (1,1,1), determinante 1. Por tanto es invertible, los nuevos vectores son LI y generan V.')
def row_col(A):
    A=M(A);R,piv=A.rref(); row=A.rowspace();col=A.columnspace();assert len(row)==len(col)==A.rank()
    return 'A='+m(A)+'; RREF='+m(R)+'. Base de filas: '+', '.join(vec(v) for v in row)+'. Base de columnas (de A): '+', '.join(vec(v) for v in col)+f'. Rango={A.rank()}.'
for num,items in [('5.33',[[[1,-3],[2,-6]],[[1,2,-1],[2,4,6],[0,0,-8]],[[1,1,2,1],[1,0,1,2],[2,1,3,4]],[[1,-3,2,2,1],[0,3,6,0,-2],[2,-3,-2,4,4],[3,-3,6,6,3],[5,-3,10,10,5]]]),('5.35',[[[2,0,2,2],[3,-4,-1,-9],[1,2,3,7],[-3,1,-2,0]],[[2,3,5,7,4],[-1,2,1,0,-2],[4,1,5,9,8]]]),('5.37',[[[1,-2,-4,3],[-3,6,12,-9],[1,0,1,3]],[[2,-4,6,8],[2,-1,3,-5],[4,-5,9,3],[0,1,-1,-2]]])]:
    e(p,num,'Hallar bases para los espacios de filas y columnas y verificar el rango.','\n\n'.join(f'**{i+1}.** '+row_col(A) for i,A in enumerate(items)))
e(p,'5.34','Obtener bases de los tres conjuntos generadores.','\n\n'.join(f'**{i+1}.** '+span(vs) for i,vs in enumerate([[(1,1,-4,-3),(2,0,2,-2),(2,-1,3,2)],[(-1,1,-2,0),(3,3,6,0),(9,0,0,3)],[(1,1,0,0),(0,0,1,1),(-2,0,2,2),(0,-3,0,3)]])))
def reduce_generators(vs):
    A=M.hstack(*map(M,vs));piv=A.rref()[1];B=M.hstack(*[A[:,i] for i in piv]);out=span(vs)
    for i in range(A.cols):
        if i not in piv:
            coeff=B.gauss_jordan_solve(A[:,i])[0];assert B*coeff==A[:,i];out+=f'\n\nVector v{i+1}: coeficientes '+vec(coeff)+' en la base seleccionada.'
    return out
e(p,'5.36','Elegir generadores LI y expresar los descartados como combinación de la base.','\n\n'.join(f'**{i+1}.** '+reduce_generators(vs) for i,vs in enumerate([[(1,-1,5,2),(-2,3,1,0),(4,-5,9,4),(0,4,2,-3),(-7,18,2,-8)],[(1,0,1,1),(-3,3,7,1),(-1,3,9,3),(-5,3,5,-1)]])))
e(p,'5.38','Comprobar si b pertenece al espacio columna de cada A y hallar coeficientes.','\n\n'.join(f'**{i+1}.** '+syscase(A,b) for i,(A,b) in enumerate([([[1,3],[4,-6]],[-2,10]),([[1,-4],[2,-8]],[0,1]),([[1,-1,1],[1,1,-1],[-1,-1,1]],[2,0,0])])))
e(p,'5.39','Probar la dependencia de columnas en matrices 3×5 y de filas en matrices 5×3.','a) Cinco vectores en ℝ³: máximo 3 LI. b) Cinco vectores fila en ℝ³: máximo 3 LI. También rango≤3 en ambos casos.')
# Orden natural de ejercicios (5.33–5.37 se generaron por familias).
# UNIDAD 6
p='unidad-6/README.md';doc(p,'Unidad 6 · Autovalores, autovectores y diagonalización','Guía de problemas 2026, ejercicios 6.1–6.30.')
sec(p,'Lo que hay que saber','Resolver det(λI−A)=0. Para cada raíz, hallar el núcleo de A−λI. La dimensión del autoespacio es su multiplicidad geométrica, a lo sumo la algebraica. Hay diagonalización real si existe una base real de autovectores. Las columnas de P son esos vectores y D coloca sus autovalores en el mismo orden.')
sec(p,'Problemas básicos','')
g1=[[[3,0],[8,-1]],[[10,-9],[4,-2]],[[0,3],[4,0]],[[-2,-7],[1,2]],[[0,0],[0,0]],[[1,0],[0,1]]]
g4=[[[4,0,1],[-2,1,0],[-2,0,1]],[[3,0,-5],[Q(1,5),-1,0],[1,1,-2]],[[-2,0,1],[-6,-2,0],[19,5,-4]],[[-1,0,1],[-1,3,0],[-4,13,-1]],[[5,0,1],[1,1,0],[-7,1,0]],[[5,6,2],[0,-1,-8],[1,0,-2]]]
g7=[[[0,0,2,0],[1,0,1,0],[0,1,-2,0],[0,0,0,1]],[[10,-9,0,0],[4,-2,0,0],[0,0,-2,-7],[0,0,1,2]]]
def ep(A,mode):
    A=M(A);lam=s.Symbol('lambda');P=A.charpoly(lam).as_expr();out='A='+m(A)+'. p(λ)='+math(s.latex(s.factor(P)))+'=0.'
    # Cuando el cúbico es irreducible, expresar las raíces mediante
    # el polinomio y sus aproximaciones; evitar radicales ilegibles.
    if A.rows==3 and any(s.degree(f,lam)==3 for f,mult in s.factor_list(P,lam)[1]):
        roots=s.nroots(P);out+=' Raíces aproximadas: '+', '.join(str(s.N(r,8)) for r in roots)+'.'
        if mode>=2:
            B=A-lam*s.eye(3)
            v=next(B[i,:].T.cross(B[j,:].T) for i,j in [(0,1),(0,2),(1,2)] if B[i,:].T.cross(B[j,:].T)!=s.zeros(3,1))
            assert all(s.rem(s.expand(z),P,lam)==0 for z in B*v)
            out+=' Para cada raíz λ, base del autoespacio: '+math(s.latex(tuple(v)))+' evaluada en λ (rango 2).'
        return out
    if mode>=1:
        vals=A.eigenvals();out+=' Raíces (con multiplicidad): '+', '.join(math(s.latex(val))+f' ({al})' for val,al in vals.items())+'.'
    if mode>=2:
        for val,al,B in A.eigenvects():
            for v in B: assert all(s.simplify(z)==0 for z in A*v-val*v)
            out+='\n\nλ='+math(s.latex(val))+': resolver (A−λI)v=0; base '+', '.join(math(s.latex(tuple(v))) for v in B)+f', dim={len(B)}; rango={A.rows-len(B)}. '+('Autoespacio complejo; no corresponde a un autovalor real.' if val.is_real is False else '')
    return out
for start,g in [(1,g1),(4,g4),(7,g7)]:
    for mode,ask in [(0,'Escribir las ecuaciones características'),(1,'Hallar los autovalores'),(2,'Hallar bases de los autoespacios')]:
        e(p,f'6.{start+mode}',ask+' de las matrices de la familia '+str(start)+'.','\n\n'.join(f'**{chr(97+i)}.** '+ep(A,mode) for i,A in enumerate(g)))
e(p,'6.10','Leer por inspección los autovalores de las tres matrices triangulares/diagonales.','El determinante de λI−A triangular es el producto de sus entradas diagonales. a) −1,5. b) 3,7,1. c) −1/3 (doble),1,1/2.')
e(p,'6.11','Autovalores de A⁹ si A es triangular superior con diagonal (1,1/2,0,2).','La diagonal de la potencia es la potencia componente a componente. Autovalores: **1, 1/512, 0, 512**.')
def diag_full(A):
    A=M(A); out=ep(A,2)
    vals=A.eigenvects();n=A.rows
    out+='\n\nMultiplicidades geométricas: '+', '.join(f'{s.sstr(val)}: {len(B)} (algebraica {al})' for val,al,B in vals)+'.'
    if A.is_diagonalizable(reals_only=True):
        P,D=A.diagonalize(reals_only=True);assert (P*D*P.inv()-A).applyfunc(s.simplify)==s.zeros(n)
        out+=' **Diagonalizable en ℝ**. P='+m(P)+', D=P⁻¹AP='+m(D)+'.'
    else:
        out+=' **No diagonalizable en ℝ**.'+(' Sí es diagonalizable en ℂ (hay una base compleja).' if A.is_diagonalizable() else ' La suma de dimensiones de los autoespacios es menor que el orden.')
    return out
diag12=[
[[4,0,1],[2,3,2],[1,0,4]],[[2,0],[1,2]],[[2,-3],[1,-1]],[[3,0,0],[0,2,0],[0,1,2]],[[-1,0,1],[-1,3,0],[-4,13,-1]],[[2,-1,0,1],[0,2,1,-1],[0,0,3,2],[0,0,0,3]],
[[-14,12],[-20,17]],[[1,0],[6,-1]],[[1,0,0],[0,1,1],[0,1,1]],[[2,0,-2],[0,3,0],[0,0,3]],[[19,-9,-6],[25,-11,-9],[17,-9,-4]],[[-1,4,-2],[-3,4,0],[-3,1,3]],[[5,0,0],[1,5,0],[0,1,5]],[[0,0,0],[0,0,0],[3,0,1]],[[-2,0,0,0],[0,-2,0,0],[0,0,3,0],[0,0,1,3]],[[-2,0,0,0],[0,-2,5,-5],[0,0,3,0],[0,0,0,3]]]
for i,A in enumerate(diag12):
    e(p,f'6.{i+12}','Estudiar autovalores, rangos, multiplicidades y diagonalización de '+m(A)+'.',diag_full(A))
sec(p,'Problemas avanzados','')
e(p,'6.28','Probar que 1/λ es autovalor de A⁻¹ si A es invertible y λ es autovalor de A.','Av=λv, v≠0. Como A invertible, λ≠0. Multiplicar por A⁻¹: v=λA⁻¹v ⇒ A⁻¹v=(1/λ)v. Conserva el autovector.')
e(p,'6.29','Probar que λ−c es autovalor de A−cI, con el mismo autovector.','(A−cI)v=Av−cv=(λ−c)v; v no nulo.')
A=M([[-2,2,3],[-2,3,2],[-4,2,5]])
out=ep(A,2)
for label,change in [('A⁻¹',lambda v:1/v),('A−3I',lambda v:v-3),('A+2I',lambda v:v+2)]:
    out+='\n\n**'+label+'**: '+ '; '.join('λ='+str(change(val))+' con base '+', '.join(vec(v) for v in B) for val,_,B in A.eigenvects())+'.'
e(p,'6.30','Encontrar autovalores y autoespacios de '+m(A)+'; deducir los de A⁻¹, A−3I y A+2I.',out)

# Modelos recientes 2026
p='finales/2026-1c/README.md';exam(p,'Final integrador · 1C 2026','Integrador 1C 2026, Álgebra Lineal 1401.')
P=M([1,1,1]);Qp=M([3,-2,1]);Rp=M([-1,-6,-3]);n=(Qp-P).cross(Rp-P);d=n.dot(P);v=M([-6,4,-2])
e(p,'1','Plano por (1,1,1),(3,−2,1),(−1,−6,−3) y recta (3,−2,1)+λ(−6,4,−2). ¿Son subespacios? Hallar el plano y la intersección.','Normal=(Q−P)×(R−P)='+vec(n)+'. '+plane(P,n)+f' El origen {"sí" if d==0 else "no"} pertenece al plano. La recta contiene el origen porque λ=1/2 da (0,0,0) en las tres coordenadas. '+line_plane(Qp,v,n,d))
e(p,'2','Probar LD de v₁=(1,2,3,4), v₂=(0,1,0,−1), v₃=(1,3,3,3), expresar cada uno por los otros dos y dar una base.','v₃=v₁+v₂, v₁=v₃−v₂, v₂=v₃−v₁. Los dos primeros son LI porque no son proporcionales; sirven como base. Dimensión 2.')
A=M([[1,1,1],[2,2,2],[1,-1,1]])
e(p,'3','(3,1,−1) resuelve αx+y+z=3; 2x+βy+2z=6; x−y+γz=1. Hallar parámetros, determinante y conjunto solución.','Sustituimos: 3α=3, 4+β=6, 2−γ=1 ⇒ α=1, β=2, γ=1. det A=0 (F₂=2F₁). '+solve_system(A,[3,6,1])+' Tres soluciones: (3,1,−1), (2,1,0), (1,1,1).')
A=M([[1,2],[3,4]]);x,y,z,w=s.symbols('x y z w');B=M([[x,y],[z,w]]);D=A*B-B*A
e(p,'4','Con A='+m(A)+', estudiar S={B∈M₂₂: AB=BA}: tres ejemplos evidentes, prueba de subespacio, forma general y tres ejemplos adicionales.','a) 0, I, A conmutan con A. b) Si AB=BA y AC=CA, A(rB+sC)=rBA+sCA=(rB+sC)A: cerrado; contiene 0. c) AB−BA='+m(D)+'=0. Igualando entradas: 2z−3y=0, 2w−2x−3y=0 (las restantes son redundantes). Entonces z=3y/2, w=x+3y/2. B='+m([[x,y],[3*y/2,x+3*y/2]])+'. Ejemplos: B=2I, B=A+I, B=2A. Se verifica que conmutan por distributividad.')
p='parciales/2026-segundo-parcial/README.md';exam(p,'Segundo parcial · 1C 2026','Segundo_pacial 1C 2026, Álgebra Lineal 1401.')
P=M([Q(5,6),-1,Q(14,3)]);v=M([Q(1,2),Q(-3,5),Q(14,5)]);n=M([3,-2,1])
e(p,'1','L='+vec(P)+'+λ'+vec(v)+', plano por (1,1,−1) con normal (3,−2,1). Decidir si son subespacios y hallar la intersección.','L contiene el origen con λ=−5/3. El plano satisface 3x−2y+z=0, contiene el origen. Son subespacios. '+line_plane(P,v,n,0)+' La intersección es el subespacio {0}, dimensión cero.')
vs=[(1,-1,5),(2,3,1),(-1,-9,13)];A=M.hstack(*map(M,vs));n=A.T.nullspace()[0];n=n*s.ilcm(*[s.denom(x) for x in n]);X=M(s.symbols('b_1 b_2 b_3'))
e(p,'2','S=span{(1,−1,5),(2,3,1),(−1,−9,13)}. Obtener ecuación de pertenencia, dimensión y decidir para u=(2,4,−1), w=(1,1,3).',span(vs)+' Normal al generado: '+vec(n)+', ecuación '+math(s.latex(n.dot(X)))+'=0. u da '+str(n.dot(M([2,4,-1])))+'; w da '+str(n.dot(M([1,1,3])))+'. Pertenecen si y solo si el resultado es cero.')
e(p,'3','Determinar LI/LD de '+m([[2,-1],[4,0]])+', '+m([[0,-3],[1,5]])+', '+m([[4,1],[7,-5]])+'; si LD, expresar una por las restantes.',independence([[(2,-1,4,0),(0,-3,1,5),(4,1,7,-5)]])+' La tercera es dos veces la primera menos la segunda.')
A=M([[1,2,-1],[4,1,a],[-2,a,2]]);roots=s.solve(A.det(),a)
e(p,'4','Determinar α para dimensiones 1, 2 y 3 del generado de (1,4,−2),(2,1,α),(−1,α,2), con bases.','Las dos primeras columnas son siempre LI (menor −7). Dimensión 1 imposible. det A='+math(s.latex(s.factor(A.det())))+'. Fuera de '+str(roots)+', dimensión 3 con base el conjunto original. Para '+str(roots)+', dimensión 2 y una base es {(1,4,−2),(2,1,α)}.')
e(p,'5','V/F: ℝ² sin (1,2) es subespacio; agregar un vector a un conjunto LD conserva dependencia; tres LI de ℝ³ forman base; una ecuación homogénea no nula en ℝ¹⁰⁰ tiene núcleo de dim 99.','a) F: (−1,−2) pertenece pero su opuesto no. b) V: extensión de una relación no trivial con coeficiente 0. c) V: LI y cardinal igual a la dimensión. d) V: rango 1, por rango–nulidad 100−1=99.')

# Datos visibles aun cuando la solución esté plegada.
def qoverride(num,body):
    path='unidad-'+num.split('.')[0]+'/README.md'
    for i,part in enumerate(documents[path]):
        if part.startswith(f'### Ejercicio {num}\n'):
            documents[path][i]=part.split('\n\n<details>',1)[0]+'\n\n'+body+'\n\n<details>'+part.split('\n\n<details>',1)[1];return
    raise ValueError(num)
def qsystems(items):
    return '\n'.join(f'- **{i+1}.** '+eqs(A,b) for i,(A,b) in enumerate(items))
def qmats(items):
    return '\n'.join(f'- **{i+1}.** '+m(A) for i,A in enumerate(items))
def qvectors(items):
    return '\n'.join(f'- **{i+1}.** '+', '.join(vec(v) for v in vs) for i,vs in enumerate(items))
qoverride('1.3',qsystems(single))
qoverride('1.4',qsystems(systems4))
qoverride('1.5',qmats(aug5))
qoverride('1.6',qmats([[[1,2,3],[0,0,0],[0,0,1]],[[1,-7,5,5],[0,1,3,2]],[[1,1,0],[0,1,0],[0,0,0]],[[1,3,0,2,0],[1,0,2,2,0],[0,0,0,0,1],[0,0,0,0,0]],[[2,3,4],[0,1,2],[0,0,3]],[[0,0,0],[0,0,0],[0,0,0]]]))
qoverride('1.7',qmats([[[1,0,0],[0,0,0],[0,0,1]],[[0,1,0],[1,0,0],[0,0,0]],[[1,1,0],[0,1,0],[0,0,0]],[[1,2,0,3,0],[0,0,1,1,0],[0,0,0,0,1],[0,0,0,0,0]],[[1,0,0,5],[0,0,1,3],[0,1,0,4]],[[1,0,3,1],[0,1,2,4]]]))
qoverride('1.8',qsystems(sys8))
qoverride('1.9','1. Cinco gaseosas y cuatro aguas cuestan 705 pesos; cuatro gaseosas y seis aguas, 760. Hallar los precios.\n2. Hay 50 habitaciones simples o dobles y 87 camas. Determinar cuántas de cada tipo.\n3. Corral de conejos y gallinas con 61 cabezas y 196 patas. Encontrar cantidades.\n4. Sesenta camiones grandes/medianos/chicos cargan 15/10/5 toneladas y recorren 400/300/100 km por día. Total: 475 toneladas y 12500 km. Hallar cantidades.\n5. Se pagan 156 pesos por 24 litros de vino, 6 kg de jamón y 12 litros de aceite. El aceite vale tres vinos; el jamón, cuatro aceites más cuatro vinos. Hallar precios unitarios.\n6. Treinta personas: hombres+mujeres=2 niños; hombres+3 mujeres=2 niños+20. Encontrar cantidades.')
qoverride('1.10',qsystems([([[1,3,5,1],[4,-7,-3,-1],[3,2,7,8]],[0,0,0]),([[1,2,3],[0,1,4],[0,0,5]],[0,0,0]),([[s.Symbol('a_11'),s.Symbol('a_12'),s.Symbol('a_13')],[s.Symbol('a_21'),s.Symbol('a_22'),s.Symbol('a_23')]],[0,0]),([[1,1],[2,2]],[0,0])]))
qoverride('1.11',qsystems([(A,[0]*len(A)) for A in hom]))
qoverride('1.12','Sistema: α variable; x+y−z=−1, −αx−(α+1)y+(α+2)z=8, −x−y+3z=6.')
qoverride('1.13','Sistema: 2kx−3y+z=7, −x+ky−3z=0, 9x+2y−2z=7.')
qoverride('1.14','Sistema: −2x+3y+5z=2, 4x−2y−8z=2, 2x−y+kz=−1.')
qoverride('1.15','Sistema: x+2y−3z=4, 3x−y+5z=2, 4x+y+(a²−14)z=a+2.')
qoverride('2.1','BA, AC+D, AE+B, AB+B, E(A+B), E(AC).')
qoverride('2.2','AB, D+E, D−E, DE, ED, −7B.')
qoverride('2.3','a) 3C−D; b) (3E)D; c) (AB)C; d) A(BC); e) (4B)C+2B; f) D+E².')
qoverride('2.4','a) fila 1 de AB; b) fila 3 de AB; c) columna 2 de AB; d) columna 1 de BA; e) fila 3 de AA; f) columna 3 de AA.')
qoverride('2.10','a) '+m([[-1,3,5],[1,-3,-5],[-1,3,5]])+' es idempotente.\n\nb) '+m([[-1,-1,-1],[0,1,0],[0,0,1]])+' es involutiva.\n\nc) El producto de dos matrices no nulas es no nulo.\n\nd) '+m([[-1,0],[0,4]])+' y '+m([[0,5],[7,0]])+' conmutan.')
qoverride('2.11','a) A+Aᵀ simétrica; b) involutiva ⇒ A=A⁻¹; c) A−Aᵀ antisimétrica; d) AAᵀ simétrica; e) idempotente ⇒ (A−I)²=I−A; f) producto de idempotentes que conmutan es idempotente; g) involutiva ⇔ (I−A)(I+A)=0.')
qoverride('3.1',qmats(mats))
qoverride('3.2','a) det(3B⁻¹); b) det(−2AᵀB); c) det((3Bᵀ)⁻¹); d) det(B⁻¹(Aᵀ)⁻¹).')
qoverride('3.6','Para A con filas r₁,r₂,r₃: a) transponer y duplicar la primera columna; b) filas (r₃,r₁,2r₁+r₂); c) filas (r₂,r₁,−2r₃+r₁).')
qoverride('3.7','a) det(A+B)=det A+det B; b) invertible ⇒ det A=0; c) producto de invertibles invertible; d) det(AAᵀ)=(det A)²; e) det A=1/det(A⁻¹); f) determinantes iguales ⇒ matrices iguales; g) suma de invertibles invertible; h) αA invertible para todo α; i) det A·det B=1 ⇒ B=A⁻¹; j) det A·det B=1 ⇒ ambas invertibles.')
qoverride('4.6','1. (3,5)+λ(1,−2), P=(1,1).\n2. (3,−2)+α(1,1), P=(5/2,−5/2).\n3. 2x+y=3, P=(0,3).\n4. 4x−3y=−2, P=(1,−2).\n5. (4,3)+t(5,−2), P=(−6,7).\n6. (−8,11)+t(2,−3), P=(−1,2).')
qoverride('4.7','1. Origen y dirección (2,−1).\n2. (0,−2), dirección (2,1).\n3. (1,−2), dirección (2,1).\n4. P=(1,−1), Q=(3,2).\n5. P=(2,−3), Q=(3,−3).\n6. A=(2,−3), B=(0,1).\n7. Abscisa 5.\n8. 5x−7y=1.\n9. Paralela a y=3 por (2,−1).\n10. Paralela a −x+3y=2 por (2,−1).\n11. Dirección de A=(1,−2) a B=(1,−1), por Q=(3,1).\n12. Origen y perpendicular a (−2,3).\n13. (−2,3), perpendicular a (1,−4).')
qoverride('4.8',qvectors(pairs))
qoverride('4.11',qvectors(triples))
qoverride('4.12','1. −2x+3y+7z=−2 y x+2y−3z=−5.\n2. 3x−5y+2z=0 y z=0.')
qoverride('4.13','−a, ||a||, a+b, a·b, α(a·b), αa, αβ, ||a+b||, a·(a+b), a/β.')
for num,it in [('4.20',lines20),('4.21',lines21)]:
    qoverride(num,'\n'.join(f'- **{i+1}.** L₁={vec(P)}+t{vec(v)}; L₂={vec(Q)}+u{vec(w)}.' for i,(P,v,Q,w) in enumerate(it)))
qoverride('4.24','1. ||u+v||²+||u−v||²=2||u||²+2||v||².\n2. u·v=(||u+v||²−||u−v||²)/4.\n3. ||u×v||²=||u||²||v||²−(u·v)².')
qoverride('4.26','**Rectas en ℝ²:**\n'+'\n'.join(f'- {vec(P)}+t{vec(v)} y {vec(Q)}+u{vec(w)}' for P,v,Q,w in l2)+'\n\n**Rectas en ℝ³:**\n'+'\n'.join(f'- {vec(P)}+t{vec(v)} y {vec(Q)}+u{vec(w)}' for P,v,Q,w in l3)+'\n\n**Planos:**\n'+qsystems(pp)+'\n\n**Recta y plano:**\n'+'\n'.join(f'- {vec(P)}+t{vec(v)}; plano normal {vec(n)}, n·X={b}' for P,v,n,b in lp)+'\n\n**Tres planos:**\n'+qsystems(p3))
qoverride('5.1','u−v, 7v+3w, −w+v, 3(u−7v), −3v−8w, 2v−(u+w).')
qoverride('5.5','1. ℝ³ con suma estándar y α(x,y,z)=(αx,y,z).\n2. Pares con x≥0 y operaciones estándar.\n3. n-tuplas (x,…,x) con operaciones estándar.\n4. Pares con suma desplazada (x+x′+1,y+y′+1), producto escalar estándar.\n5. Matrices [[a,1],[1,b]].\n6. Matrices diagonales [[a,0],[0,b]].\n7. Matrices [[a,a+b],[a+b,b]].')
qoverride('5.10','Matrices objetivo: '+m([[6,3],[0,8]])+', '+m([[-1,7],[5,1]])+', '+m([[0,0],[0,0]])+', '+m([[6,-1],[-8,-8]])+'.')
qoverride('5.11','1. (1,2),(−3,−6).\n2. (1,2),(5,2),(0,5).\n3. '+m([[1,3],[2,0]])+' y '+m([[-1,-3],[-2,0]])+'.')
for num,it in [('5.12',z12),('5.13',z13),('5.14',z14),('5.15',[[(1,0,-2),(3,1,2),(1,-1,0)],[(2,-1,4),(4,2,3),(2,7,-6)]]),('5.16',[[(3,-6,9),(2,-4,6),(1,1,1)],[(2,-1,4),(4,2,3),(2,7,6)],[(4,6,8),(2,3,4),(-2,-3,-4)]]),('5.21',[[(2,1),(3,0)],[(4,1),(-7,-8)],[(0,0),(1,3)],[(3,9),(-4,-12)]]),('5.22',[[(1,0,0),(2,2,0),(3,3,3)],[(3,1,-4),(2,5,6),(1,4,8)],[(2,-3,1),(4,1,1),(0,-7,1)],[(1,6,4),(2,4,-1),(-1,2,5)]]),('5.34',[[(1,1,-4,-3),(2,0,2,-2),(2,-1,3,2)],[(-1,1,-2,0),(3,3,6,0),(9,0,0,3)],[(1,1,0,0),(0,0,1,1),(-2,0,2,2),(0,-3,0,3)]]),('5.36',[[(1,-1,5,2),(-2,3,1,0),(4,-5,9,4),(0,4,2,-3),(-7,18,2,-8)],[(1,0,1,1),(-3,3,7,1),(-1,3,9,3),(-5,3,5,-1)]])]:
    qoverride(num,qvectors(it))
qoverride('5.20','a) tres vectores (1,2),(0,3),(2,7) en ℝ²; b) dos vectores (−1,3,2),(6,1,1) en ℝ³; c) polinomios 1+x+x², x−1 en P₂; d) cinco matrices de M₂₂.')
qoverride('5.23',qmats([[[3,6],[3,-6]],[[0,-1],[-1,0]],[[0,-8],[-12,-4]],[[1,0],[-1,2]]]))
qoverride('5.30','a) 3x−2y+5z=0; b) x−y=0; c) (2t,−t,4t); d) b=a+c.')
qoverride('5.33',qmats([[[1,-3],[2,-6]],[[1,2,-1],[2,4,6],[0,0,-8]],[[1,1,2,1],[1,0,1,2],[2,1,3,4]],[[1,-3,2,2,1],[0,3,6,0,-2],[2,-3,-2,4,4],[3,-3,6,6,3],[5,-3,10,10,5]]]))
qoverride('5.35',qmats([[[2,0,2,2],[3,-4,-1,-9],[1,2,3,7],[-3,1,-2,0]],[[2,3,5,7,4],[-1,2,1,0,-2],[4,1,5,9,8]]]))
qoverride('5.37',qmats([[[1,-2,-4,3],[-3,6,12,-9],[1,0,1,3]],[[2,-4,6,8],[2,-1,3,-5],[4,-5,9,3],[0,1,-1,-2]]]))
qoverride('5.38','\n'.join(f'- {m(A)}; b={vec(b)}' for A,b in [([[1,3],[4,-6]],[-2,10]),([[1,-4],[2,-8]],[0,1]),([[1,-1,1],[1,1,-1],[-1,-1,1]],[2,0,0])]))
for start,G in [(1,g1),(4,g4),(7,g7)]:
    for offset in range(3): qoverride(f'6.{start+offset}',qmats(G))
qoverride('6.10',qmats([[[-1,6],[0,5]],[[3,0,0],[-2,7,0],[4,8,1]],[[-Q(1,3),0,0,0],[0,-Q(1,3),0,0],[0,0,1,0],[0,0,0,Q(1,2)]]]))
qoverride('6.11',m([[1,3,7,11],[0,Q(1,2),3,8],[0,0,0,4],[0,0,0,2]]))

# Escribir las páginas
import re
for path,parts in documents.items():
    if path.startswith('unidad-5/'):
        ids=[i for i,v in enumerate(parts) if v.startswith('### Ejercicio 5.3')]
        if ids:
            ordered=sorted([parts[i] for i in ids],key=lambda t:int(re.match(r'### Ejercicio 5\.(\d+)',t)[1]))
            for i,v in zip(ids,ordered):parts[i]=v
    f=ROOT/path;f.parent.mkdir(parents=True,exist_ok=True);f.write_text('\n---\n\n'.join(parts),encoding='utf-8')
print('Generados',len(documents),'documentos con',sum(v.count('### Ejercicio') for p in documents.values() for v in p),'ejercicios numerados.')
