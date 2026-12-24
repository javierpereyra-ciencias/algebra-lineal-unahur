"""Genera los README de las seis unidades y de los exámenes.

El contenido está en unidades_1_2_3.py, unidades_4_5_6.py y examenes.py.
Las cuentas las hace SymPy con números exactos y se comprueban al generar (ayudas.py).
"""
import unidades_1_2_3  # noqa: F401
import unidades_4_5_6  # noqa: F401
import examenes  # noqa: F401
from paginas import escribir

escribir()
