"""Gráficos propios para la unidad 4. Requiere matplotlib."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
out=Path(__file__).resolve().parents[1]/'unidad-4'/'img'
out.mkdir(parents=True,exist_ok=True)
def setup(ax,title,xlim,ylim):
    ax.set_title(title,fontsize=12,weight='bold',loc='left')
    ax.set_aspect('equal',adjustable='box');ax.set_xlim(*xlim);ax.set_ylim(*ylim)
    ax.axhline(0,color='#97a3b3',lw=.8);ax.axvline(0,color='#97a3b3',lw=.8)
    ax.grid(alpha=.20);ax.set_xlabel('x');ax.set_ylabel('y')
    for sp in ax.spines.values():sp.set_visible(False)
def arrow(ax,vec,lab,col,start=(0,0)):
    x,y=start;u,v=vec
    ax.annotate('',(x+u,y+v),(x,y),arrowprops=dict(arrowstyle='-|>',color=col,lw=2.4,mutation_scale=15))
    ax.annotate(lab,(x+u,y+v),xytext=(4,6),textcoords='offset points',color=col,fontsize=9,weight='bold')
fig,ax=plt.subplots(figsize=(7.6,5.2),layout='constrained')
setup(ax,'Suma vectorial · regla del paralelogramo',(-4,8),(-3,5))
arrow(ax,(2,3),'u = (2,3)','#1266a8');arrow(ax,(4,-1),'v = (4,−1)','#af4e2b')
arrow(ax,(-3,2),'w = (−3,2)','#697587');arrow(ax,(6,2),'u + v = (6,2)','#148260')
ax.plot([2,6,4],[3,2,-1],ls='--',lw=1.4,color='#148260');fig.savefig(out/'4-1-vectores.png',dpi=170);plt.close(fig)
fig,axs=plt.subplots(1,3,figsize=(10,3.6),layout='constrained')
for ax,U,V,title,lim in zip(axs,[(3,5),(-2,9),(7,0)],[(-6,-10),(6,10),(0,-23)],['Paralelos','Ninguno','Ortogonales'],[12,12,25]):
    setup(ax,title,(-lim,lim),(-lim,lim));arrow(ax,U,'u','#1266a8');arrow(ax,V,'v','#af4e2b')
fig.savefig(out/'4-5-pares.png',dpi=170);plt.close(fig)
