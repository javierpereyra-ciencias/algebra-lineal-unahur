"""Gráficos propios para la unidad 4. Requiere matplotlib."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

out = Path(__file__).resolve().parents[1] / 'unidad-4' / 'img'
out.mkdir(parents=True, exist_ok=True)
AZUL, ROJO, VERDE, GRIS = '#1266a8', '#af4e2b', '#148260', '#5d6978'
plt.rcParams.update({'font.size': 13})


def setup(ax, title, xlim, ylim):
    ax.set_title(title, fontsize=14, weight='bold', loc='left')
    ax.set_aspect('equal', adjustable='box'); ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    ax.axhline(0, color='#97a3b3', lw=1); ax.axvline(0, color='#97a3b3', lw=1)
    ax.grid(alpha=.25)
    for sp in ax.spines.values(): sp.set_visible(False)


def arrow(ax, v, lab, col, off=(4, 6)):
    ax.annotate('', v, (0, 0), arrowprops=dict(arrowstyle='-|>', color=col, lw=2.6, mutation_scale=17))
    ax.annotate(lab, v, xytext=off, textcoords='offset points', color=col, fontsize=13, weight='bold')


# 4.1
fig, ax = plt.subplots(figsize=(7.6, 4.6), layout='constrained')
setup(ax, 'Suma con la regla del paralelogramo', (-4.6, 9), (-2.4, 4.6))
ax.plot([2, 6, 4], [3, 2, -1], ls='--', lw=1.6, color=VERDE)
arrow(ax, (2, 3), 'u = (2, 3)', AZUL); arrow(ax, (4, -1), 'v = (4, −1)', ROJO, (6, -14))
arrow(ax, (-3, 2), 'w = (−3, 2)', GRIS, (-34, 8)); arrow(ax, (6, 2), 'u + v = (6, 2)', VERDE)
fig.savefig(out / '4-1-vectores.png', dpi=150); plt.close(fig)

# 4.5
fig, axs = plt.subplots(1, 3, figsize=(10, 3.9), layout='constrained')
for ax, U, V, title, lim in zip(axs, [(3, 5), (-2, 9), (7, 0)], [(-6, -10), (6, 10), (0, -23)], ['1) Paralelos', '2) Ninguna', '3) Ortogonales'], [13, 13, 26]):
    setup(ax, title, (-lim, lim), (-lim, lim)); arrow(ax, U, 'u', AZUL); arrow(ax, V, 'v', ROJO, (-14, 0) if V[0] < 0 else (8, 2))
fig.savefig(out / '4-5-pares.png', dpi=150); plt.close(fig)

# 4.21: punto y dirección de cada recta, con su intersección
casos = [((2, 1), (3, 2), (1, 2), (1, -1)), ((0, 2), (4, 2), (1, 6), (1, -3)), ((0, 4), (1, 0), (1, 2), (1, 1)), ((4, 0), (2, 1), (4, 0), (2, 1)), ((0, 5), (1, -3), (1, 1), (-1, 3))]
tit = ['1) Se cortan', '2) Se cortan', '3) Se cortan', '4) Es la misma recta', '5) Paralelas']
fig, axs = plt.subplots(2, 3, figsize=(10, 7), layout='constrained'); axs = axs.ravel()
for ax, (P, v, R, w), t in zip(axs, casos, tit):
    setup(ax, t, (-2, 7), (-2, 7)); k = np.array([-20, 20])
    P, v, R, w = map(np.array, (P, v, R, w)); misma = t[0] == '4'
    ax.plot(P[0] + k * v[0], P[1] + k * v[1], color=AZUL, lw=7 if misma else 2.6, alpha=.4 if misma else 1, label='L₁')
    ax.plot(R[0] + k * w[0], R[1] + k * w[1], color=ROJO, lw=2.4, ls='--' if misma else '-', label='L₂')
    A = np.array([v, -w]).T
    if abs(np.linalg.det(A)) > 1e-9:
        X = P + np.linalg.solve(A, R - P)[0] * v; ax.plot(*X, 'o', color='#1d2733', ms=9, zorder=5)
h, l = axs[0].get_legend_handles_labels()
axs[5].axis('off'); axs[5].legend(h, l, loc='center', fontsize=17, frameon=False)
fig.savefig(out / '4-21-rectas.png', dpi=130); plt.close(fig)


# 4.26 E: posiciones de tres planos (dibujo esquemático)
def plano(ax, n, d, col, alpha=.42):
    n = np.array(n, float); i = int(np.argmax(np.abs(n))); o = [j for j in range(3) if j != i]
    a, b = np.meshgrid(np.linspace(-2, 2, 2), np.linspace(-2, 2, 2)); X = [None] * 3
    X[o[0]], X[o[1]] = a, b; X[i] = (d - n[o[0]] * a - n[o[1]] * b) / n[i]
    ax.plot_surface(*X, color=col, alpha=alpha, edgecolor=col, lw=1.2, shade=False)


fig = plt.figure(figsize=(7.6, 7), layout='constrained')
dib = [('1) El mismo plano', [((0, 0, 1), 0, AZUL)]), ('2) y 5) Tres paralelos', [((0, 0, 1), -1.5, AZUL), ((0, 0, 1), 0, ROJO), ((0, 0, 1), 1.5, VERDE)]),
       ('3) Una recta en común', [((0, 0, 1), 0, AZUL), ((0, 1, 0), 0, ROJO)]), ('4) Un punto en común', [((0, 0, 1), 0, AZUL), ((0, 1, 0), 0, ROJO), ((1, 0, 0), 0, VERDE)])]
for i, (t, ps) in enumerate(dib):
    ax = fig.add_subplot(2, 2, i + 1, projection='3d', computed_zorder=False); ax.set_title(t, fontsize=14, weight='bold')
    for p in ps: plano(ax, *p)
    if t[0] == '3': ax.plot([-2, 2], [0, 0], [0, 0], color='#1d2733', lw=3.5, zorder=9)
    if t[0] == '4': ax.plot([0], [0], [0], 'o', color='#1d2733', ms=10, zorder=9)
    ax.set_xlim(-2, 2); ax.set_ylim(-2, 2); ax.set_zlim(-2, 2); ax.set_axis_off(); ax.view_init(20, -55); ax.set_box_aspect((1, 1, .9), zoom=1.08)
fig.savefig(out / '4-26-planos.png', dpi=130); plt.close(fig)
