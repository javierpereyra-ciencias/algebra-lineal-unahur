# Herramientas

Generan las páginas, los gráficos y los PDF. No hace falta instalar nada para leer el material.

Desde la raíz del repositorio:

```bash
python -m pip install -r herramientas/requirements.txt
python herramientas/generar_soluciones.py
python herramientas/graficos.py
cd herramientas && npm install && node generar_pdf.mjs
```

| Archivo | Para qué sirve |
|---|---|
| `unidades_1_2_3.py`, `unidades_4_5_6.py`, `examenes.py` | Las consignas y las explicaciones. Para corregir un ejercicio, se edita acá y no en el README de la unidad. |
| `ayudas.py` | Redacta los pasos: reducción por filas, determinantes, rectas, planos, bases y autovalores. |
| `paginas.py` | Arma las páginas y parte las fórmulas largas para que entren en el celular. |
| `graficos.py` | Dibuja los gráficos de la unidad 4. |
| `generar_pdf.mjs` | Pasa cada página a PDF. Necesita Node.js y Chrome. |

Al generar se comprueban con números exactos las reducciones por filas, las soluciones de los sistemas, las inversas, las bases y las diagonalizaciones. Si una cuenta no da, el programa se detiene. Las explicaciones y las demostraciones no se comprueban solas.
