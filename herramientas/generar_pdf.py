"""Genera fuentes .tex y PDFs con LaTeX real, a partir de nuestros README.
Requiere Pandoc y XeLaTeX (TeX Live o MiKTeX), con DejaVu Sans y Latin Modern Math.
Ejecutar desde cualquier directorio: python herramientas/generar_pdf.py
"""
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
HEADER = r'''
\usepackage{amsmath,amssymb,mathtools}
\usepackage{xcolor,fancyhdr,titlesec,adjustbox}
\definecolor{azulUN}{HTML}{123D65}
\definecolor{acento}{HTML}{147D85}
\titleformat{\section}{\Large\bfseries\color{azulUN}}{}{0pt}{}
\titleformat{\subsection}{\large\bfseries\color{azulUN}}{}{0pt}{}
\titleformat{\subsubsection}{\normalsize\bfseries\color{acento}}{}{0pt}{}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\color{azulUN}ÁLGEBRA LINEAL · UNAHUR}
\fancyhead[R]{\small Material de estudio no oficial}
\fancyfoot[R]{\small\thepage}
\setlength{\headheight}{15pt}
\setlength{\emergencystretch}{3em}
\allowdisplaybreaks
'''


def convert_markdown(text):
    # Las soluciones se muestran en la versión imprimible.
    text = re.sub(r'^<details>\s*$|^</details>\s*$', '', text, flags=re.M)
    text = re.sub(r'^<summary>.*?</summary>\s*$', '**Solución.**\n', text, flags=re.M)
    text = re.sub(r'^\[← Volver.*$', '', text, flags=re.M)
    # GitHub usa $`...`$; Pandoc espera $...$. Las matrices grandes van centradas.
    def pair(m):
        a, b = m.group(1), m.group(2)
        if '\\begin{bmatrix}' not in a or '\\begin{bmatrix}' not in b:
            return m.group(0)
        tex = r'\begin{gathered}' + a + r'\\[3pt]\Downarrow\\[3pt]' + b + r'\end{gathered}'
        return '\n\n$$\n' + tex + '\n$$\n\n'
    text = re.sub(r'\$`([^`]+)`\$\s*→\s*\$`([^`]+)`\$', pair, text)
    def formula(m):
        tex = m.group(1).strip()
        if ('\\begin{bmatrix}' in tex and (tex.count('\\\\') >= 1 or tex.count('&') >= 4)) or len(tex)>100:
            return '\n\n$$\n' + tex + '\n$$\n\n'
        return '$' + tex + '$'
    text = re.sub(r'\$`([^`]+)`\$', formula, text)
    # Captura puntuación inmediatamente posterior a un bloque matemático.
    text = re.sub(r'\n\$\$\n\n([.,;])', r'\1\n$$\n\n', text)
    return text



def export(doc, header):
    source = doc.read_text(encoding='utf-8')
    title = source.splitlines()[0].removeprefix('# ')
    md = convert_markdown('\n'.join(source.splitlines()[1:]))
    output = doc.parent / doc.parent.name
    args = ['pandoc', '-f', 'markdown+tex_math_dollars', '-t', 'latex', '-s',
            '--include-in-header', str(header), '-V', 'geometry:margin=21mm',
            '-V', 'papersize:a4', '-V', 'fontsize:11pt', '-V', 'mainfont:DejaVu Sans',
            '-V', 'mathfont:Latin Modern Math', '-V', 'colorlinks:true',
            '-M', f'title={title}', '-M', 'author=Javier Pereyra · Material de estudio asistido por IA',
            '-o', str(output.with_suffix('.tex'))]
    subprocess.run(args, input=md, text=True, encoding='utf-8', cwd=doc.parent, check=True)
    # Se conserva la fuente .tex; los auxiliares se generan fuera del repositorio.
    with tempfile.TemporaryDirectory() as work:
        cmd = ['xelatex', '-interaction=nonstopmode', '-halt-on-error',
               '-output-directory='+work, output.with_suffix('.tex').name]
        proc = subprocess.run(cmd, cwd=doc.parent, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        if proc.returncode:
            raise RuntimeError(f'{doc}:\n{proc.stdout[-5000:]}')
        log = (Path(work) / (output.name+'.log')).read_text(errors='replace')
        warnings = [l for l in log.splitlines() if 'Overfull' in l or 'Missing character' in l]
        if warnings:
            print(f'{doc.parent.name}: {len(warnings)} advertencias; {warnings[:3]}')
        output.with_suffix('.pdf').write_bytes((Path(work) / (output.name+'.pdf')).read_bytes())
    print(f'PDF y LaTeX: {output.relative_to(ROOT)}', flush=True)


def main():
    paths = sorted([*ROOT.glob('unidad-*/README.md'), *ROOT.glob('parciales/*/README.md'), *ROOT.glob('finales/*/README.md')])
    with tempfile.TemporaryDirectory() as tmp:
        header = Path(tmp) / 'preamble.tex'
        header.write_text(HEADER, encoding='utf-8')
        for doc in paths:
            export(doc, header)

if __name__ == '__main__':
    main()
