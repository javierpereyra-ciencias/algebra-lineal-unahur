"""Arma las páginas: encabezados, consignas, soluciones plegables e incisos."""
import re
from pathlib import Path
from ayudas import eqs, m, math

ROOT = Path(__file__).resolve().parents[1]
paginas = {}
actual = None
AVISO = '> Material de un estudiante, no oficial, elaborado con asistencia de IA. Las consignas están reformuladas. Puede tener errores.'


def L(t):
    """$...$ pasa a $`...`$, la escritura que GitHub dibuja sin confundirse con Markdown."""
    partes = re.split(r'(\$`.*?`\$)', t)
    return ''.join(p if i % 2 else re.sub(r'(?<!\\)\$(?=\S)([^$\n]+?)(?<=\S)\$(?!\d)', lambda g: math(g[1]), p) for i, p in enumerate(partes))


def ancho(t):
    """Ancho aproximado de una fórmula, en letras."""
    def matriz(g):
        filas = [f.split('&') for f in g[2].split(r'\\\\')]
        return 'm' * round(sum(max(ancho(f[j]) for f in filas if j < len(f)) + 1.7 for j in range(max(map(len, filas)))))
    t = re.sub(r'\\begin\{(.matrix)\}(.*?)\\end\{\1\}', matriz, t)
    t = re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}', lambda g: max(g[1], g[2], key=len), t)
    t = re.sub(r'\\(left|right|[,;: ])', '', t)
    t = re.sub(r'\\[a-zA-Z]+', 'm', t)
    return len(re.sub(r'[{}^_\s]', '', t)) + .9 * len(re.findall(r'[=+]|(?<=\w)-', t))


def cortar(t, signos):
    """Separa una fórmula en los signos que no están dentro de paréntesis, llaves ni matrices."""
    partes, nivel, desde, i = [], 0, 0, 0
    while i < len(t):
        if t.startswith(r'\begin', i): nivel += 1; i += 6; continue
        if t.startswith(r'\end', i): nivel -= 1; i += 4; continue
        if t[i] in '({': nivel += 1
        elif t[i] in ')}': nivel -= 1
        elif nivel == 0 and t[i] in signos and t[desde:i].strip(' =') and t[:i].rstrip()[-1] not in '=+-(':
            partes.append(t[desde:i]); desde = i
        i += 1
    return partes + [t[desde:]]


def angostar(t, limite=31):
    """Parte las fórmulas largas en varias para que en el celular bajen de renglón."""
    def f(g):
        if ancho(g[1]) <= limite: return g[0]
        piezas = []
        for p in cortar(g[1], '='):
            sub = [p] if ancho(p) <= limite else cortar(p, '+-')
            for q in sub:
                if piezas and q is not sub[0] and ancho(piezas[-1] + q) <= limite: piezas[-1] += q
                else: piezas.append(q)
        return ' '.join(math(('{}' if p.lstrip()[0] in '+-' and i else '') + p.strip()) for i, p in enumerate(piezas))
    t = re.sub(r'\$`(.*?)`\$', f, t)
    return re.sub(r'`\$([.,;])(?=\s)', r'\1`$', t)      # el punto va adentro para que no quede solo en otro renglón


def _nueva(ruta, titulo, intro):
    global actual
    actual = ruta
    paginas[ruta] = [f"# {titulo}\n\n[← Volver al índice]({'../' * ruta.count('/')}README.md) · [Descargar en PDF]({Path(ruta).parent.name}.pdf)\n\n{intro}\n\n{AVISO}\n"]


def unidad(n, titulo, rango):
    _nueva(f'unidad-{n}/README.md', f'Unidad {n} · {titulo}', f'Ejercicios {rango} de la guía 2026. Intentá resolver cada uno antes de abrir la solución.')


def examen(ruta, titulo, fuente):
    _nueva(f'{ruta}/README.md', titulo, f'Modelo tomado en la UNAHUR ({fuente}). No se incluye el examen original.')


def sec(titulo, cuerpo=''):
    paginas[actual].append(L(f'## {titulo}\n' + (f'\n{cuerpo}\n' if cuerpo else '')))


def ex(num, consigna, solucion):
    paginas[actual].append(L(f'### Ejercicio {num}\n\n{consigna}\n\n<details>\n<summary><b>Ver solución</b></summary>\n\n{solucion}\n\n</details>\n'))


def marca(i, estilo): return f'**{i+1})**' if estilo == '1' else f'**{chr(97+i)})**'
def incisos(textos, estilo='1'): return '\n\n'.join(f'{marca(i, estilo)} {t}' for i, t in enumerate(textos))
def letras(t): return re.sub(r'(?m)^\*\*(\d+)\)\*\*', lambda g: f'**{chr(96+int(g[1]))})**', t)
def matrices(items, estilo='1'): return incisos((m(A) for A in items), estilo)
def sistemas(items, estilo='1'): return incisos((eqs(A, b, v) for A, b, v in items), estilo)


def escribir():
    for ruta, partes in paginas.items():
        texto = ''
        for i, p in enumerate(partes):
            # Línea divisoria entre ejercicios, pero no debajo del título de una sección.
            texto += ('' if i == 0 else '\n' if partes[i-1].startswith('## ') else '\n---\n\n') + p
        texto = angostar(texto)
        f = ROOT / ruta
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(texto, encoding='utf-8', newline='\n')
    print('Páginas:', len(paginas), '· ejercicios:', sum(p.startswith('### ') for ps in paginas.values() for p in ps))
