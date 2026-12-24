# Herramientas de verificación y generación

Desde la raíz del repositorio:

```bash
python -m pip install -r herramientas/requirements.txt
python herramientas/generar_soluciones.py
python herramientas/graficos.py
python herramientas/generar_pdf.py
```

Los resultados son exactos (racionales) cuando la consigna lo permite. El generador comprueba en tiempo de ejecución reducciones por filas contra RREF de SymPy, soluciones por sustitución, inversas mediante productos, bases del núcleo mediante rango y nulidad, y diagonalización mediante PDP⁻¹.

Para recompilar los PDFs necesitás **Pandoc, XeLaTeX** (TeX Live o MiKTeX), las fuentes DejaVu Sans y Latin Modern Math y los paquetes habituales de LaTeX. El generador conserva un archivo `.tex` por unidad y examen, con matrices, fracciones y expresiones matemáticas compuestas en LaTeX. No es necesario instalar nada para leer los PDF ya generados.

Las demostraciones y los razonamientos escritos se deben contrastar con las definiciones y el material de clase: la comprobación computacional no certifica las explicaciones en castellano ni la transcripción completa de todas las consignas.
