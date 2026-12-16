import os, textwrap, subprocess
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon
from xml.sax.saxutils import quoteattr
from data import *
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.abspath(os.path.join(HERE,'..')); os.makedirs(OUT,exist_ok=True)
plt.rcParams['svg.fonttype']='none'
NAVY='#16365C'
COL=[('#16365C','#FFFFFF'),('#DCE6F2','#16365C'),('#EEF3F9','#16365C'),('#FFFFFF','#16365C')]
TITLE='Blood Donor Network'
STAMP='Naman Jain · 24BKT0140'
def wp(i): return f'{i} {W[i][1]}'
# ---- four trees: (label, [children]) ; leaves carry product WP id
def product():
    br=[]
    for b,bn in BR.items():
        kids=[]
        for k,kn in L2.items():
            if k[0]==b: kids.append((f'{k} {kn}',[(wp(i),[]) for i in IDS if i.startswith(k+'.')]))
        br.append((f'{b} {bn}',kids))
    return (TITLE,br)
def grouped(groups,names,tag=True):
    br=[]
    for n,(gk,gn) in enumerate(names,1):
        ids=[i for i in IDS if groups(W[i])==gk]
        kids=[(f'{n}.{j} {W[i][1]} [{i}]',[]) for j,i in enumerate(ids,1)]
        br.append((f'{n} {gn}',kids))
    return (TITLE,br)
PH=[('Project management','Project management'),('Requirements','Requirements'),('Design','Design'),('Implementation','Implementation'),('Testing','Testing'),('Deployment','Deployment')]
LOC=[('Vellore','Vellore location (backend, database, documentation)'),('Chennai','Chennai location (web and mobile screens)'),('Cloud','Cloud (testing, deployment, monitoring)')]
ROLE=[('Product owner','Product owner'),('Architect','Architect'),('Developer','Developer'),('Quality lead','Quality lead'),('Scrum master and DevOps','Scrum master and DevOps')]
VIEWS={'product':('Product-based WBS',product(),[0.9,1.9,1.8,2.5]),
'process':('Process-based WBS',grouped(lambda w:w[6],PH,0),[0.9,1.6,3.0]),
'geographic':('Geographic-based WBS',grouped(lambda w:w[7],LOC,0),[0.9,2.4,3.0]),
'role':('Role-based WBS',grouped(lambda w:w[5],ROLE,0),[0.9,1.9,3.0])}
for k,(t,tr,cw) in VIEWS.items():
    n=0
    def cnt(x):
        return 1 if not x[1] else sum(cnt(c) for c in x[1])
    assert cnt(tr)==25,(k,cnt(tr))   # 100% rule: all 25 work packages appear exactly once
def leaves(x): return [x[0]] if not x[1] else [l for c in x[1] for l in leaves(c)]
for k,(t,tr,cw) in VIEWS.items():
    ids=[l.split('[')[-1].rstrip(']') if '[' in l else l.split()[0] for l in leaves(tr)]
    assert sorted(ids)==sorted(IDS),k
GAP=0.3; ROWH=0.34
def layout(tr,cw):
    nodes=[];edges=[];cnt=[0]
    xs=[0]
    for w in cw[:-1]: xs.append(xs[-1]+w+GAP)
    def rec(x,d,par):
        nid=len(nodes); nodes.append(None)
        if not x[1]:
            y=cnt[0]*ROWH+ROWH/2; cnt[0]+=1
        else:
            ys=[rec(c,d+1,nid) for c in x[1]]; y=(min(ys)+max(ys))/2
        col=min(d,len(cw)-1) if x[1] or d>=len(cw)-1 else d
        nodes[nid]=dict(label=x[0],d=d,x=xs[col],w=cw[col],y=y,leaf=not x[1])
        if par is not None: edges.append((par,nid))
        return y
    rec(tr,0,None)
    # the root's edges were recorded child-first; fine
    return nodes,edges
def png(key,path):
    t,tr,cw=VIEWS[key]; nodes,edges=layout(tr,cw)
    Wd=sum(cw)+GAP*(len(cw)-1)+0.1; H=max(n['y'] for n in nodes)+ROWH+0.1
    fig=plt.figure(figsize=(Wd,H+0.1)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(-0.05,Wd-0.05); ax.set_ylim(H+0.05,-0.15); ax.axis('off')
    for a,b in edges:
        A,B=nodes[a],nodes[b]; xm=A['x']+A['w']+GAP/2
        ax.plot([A['x']+A['w'],xm,xm,B['x']],[A['y'],A['y'],B['y'],B['y']],color='#7F8FA6',lw=0.8,zorder=1)
    for n in nodes:
        h=ROWH*0.86 if n['d']>0 else ROWH*1.5
        f,tc=COL[min(n['d'],3)]
        ax.add_patch(FancyBboxPatch((n['x'],n['y']-h/2),n['w'],h,boxstyle='round,pad=0,rounding_size=0.04',fc=f,ec=NAVY,lw=0.7,zorder=2))
        chars=int(n['w']/0.052)
        ax.text(n['x']+n['w']/2,n['y'],textwrap.fill(n['label'],chars),ha='center',va='center',fontsize=7 if n['leaf'] else 7.2,color=tc,zorder=3,fontweight='bold' if n['d']<2 else 'normal',linespacing=1.05)
    fig.text(0.99,0.004,STAMP,ha='right',va='bottom',fontsize=7,color='#555555')
    fig.savefig(path,dpi=200); fig.savefig(path.replace('.png','.svg')); plt.close(fig)
def drawio(key,path):
    t,tr,cw=VIEWS[key]; nodes,edges=layout(tr,cw); S=110
    cells=['<mxCell id="0"/>','<mxCell id="1" parent="0"/>']
    for i,n in enumerate(nodes):
        f,tc=COL[min(n['d'],3)]; h=ROWH*0.86 if n['d']>0 else ROWH*1.5
        st=f'rounded=1;whiteSpace=wrap;html=1;fillColor={f};strokeColor={NAVY};fontColor={tc};fontSize={9 if n["leaf"] else 10};'+('fontStyle=1;' if n['d']<2 else '')
        cells.append(f'<mxCell id="n{i}" value={quoteattr(n["label"])} style="{st}" vertex="1" parent="1"><mxGeometry x="{n["x"]*S:.0f}" y="{(n["y"]-h/2)*S:.0f}" width="{n["w"]*S:.0f}" height="{h*S:.0f}" as="geometry"/></mxCell>')
    for j,(a,b) in enumerate(edges):
        cells.append(f'<mxCell id="e{j}" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=none;strokeColor=#7F8FA6;exitX=1;exitY=0.5;entryX=0;entryY=0.5;" edge="1" parent="1" source="n{a}" target="n{b}"><mxGeometry relative="1" as="geometry"/></mxCell>')
    H_=max(n['y'] for n in nodes)*S+60; cells.append(f'<mxCell id="stamp" value={quoteattr(STAMP)} style="text;html=1;align=right;fontSize=10;fontColor=#555555;" vertex="1" parent="1"><mxGeometry x="{(sum(cw)+GAP*(len(cw)-1)-2.4)*S:.0f}" y="{H_:.0f}" width="240" height="20" as="geometry"/></mxCell>')
    open(path,'w').write(f'<mxfile host="app.diagrams.net"><diagram name={quoteattr(VIEWS[key][0])} id="wbs-{key}"><mxGraphModel dx="1200" dy="800" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1169" pageHeight="827" math="0" shadow="0"><root>{"".join(cells)}</root></mxGraphModel></diagram></mxfile>')
FN={'product':'wbs-1-product','process':'wbs-2-process','geographic':'wbs-3-geographic','role':'wbs-4-role'}
for k in VIEWS: png(k,f'{OUT}/{FN[k]}.png'); drawio(k,f'{OUT}/{FN[k]}.drawio')
# ---- Gantt (leveled single-resource schedule)
BC={'1':'#4C78A8','2':'#F58518','3':'#54A24B','4':'#B279A2','5':'#72B7B2','6':'#9D9D9D'}
rows=sorted(IDS,key=lambda i:(S[i],i)); n=len(rows)
fig,ax=plt.subplots(figsize=(9.2,7.6))
for r,i in enumerate(rows):
    a,b=cal(S[i]),cal(F[i]); crit=i in CRIT
    ax.barh(r,b-a,left=a,height=0.62,color=BC[i[0]],edgecolor='#C00000' if crit else 'none',linewidth=1.6 if crit else 0)
for m,nm,pr in MS:
    r=n+int(m[1])-1; x=cal(MSS[m]); ax.add_patch(Polygon([[x,r-.4],[x+2.2,r],[x,r+.4],[x-2.2,r]],color='#C00000')); ax.text(x+3.2,r,f'{m} {nm}',va='center',fontsize=6.5)
labels=[f'{i} {W[i][1]}' for i in rows]+[f'{m} {nm}' for m,nm,_ in MS]+[f'Sprint reviews S1 to S{NWEEKS} (every Friday)']
for k,dd in SPR:
    x=7*(k-1)+5; ax.add_patch(Polygon([[x,n+5-.35],[x+1.6,n+5],[x,n+5+.35],[x-1.6,n+5]],color='#1F77B4'))
ax.set_yticks(range(n+6)); ax.set_yticklabels(labels,fontsize=6.5); ax.invert_yaxis()
tk=list(range(0,int(cal(LEVELED))+14,28)); ax.set_xticks(tk); ax.set_xticklabels([(START+dt.timedelta(days=x)).strftime('%d %b %y') for x in tk],fontsize=6.5,rotation=30)
ax.grid(axis='x',color='#DDDDDD',lw=.5); ax.set_axisbelow(True); ax.set_xlim(-2,cal(LEVELED)+120)
ax.set_title('Red outline = critical path; blue diamonds = weekly sprint reviews',fontsize=8)
for s in ax.spines.values(): s.set_visible(False)
fig.tight_layout(); fig.text(0.99,0.004,STAMP,ha='right',va='bottom',fontsize=7,color='#555555'); fig.savefig(f'{OUT}/gantt-chart.png',dpi=200); fig.savefig(f'{OUT}/gantt-chart.svg'); fig.savefig(f'{OUT}/gantt-chart.pdf'); plt.close(fig)
# ---- network diagram
dot=['digraph G{label="Naman Jain · 24BKT0140";labelloc=b;labeljust=r;fontsize=11;fontname="Helvetica";rankdir=TB;nodesep=0.15;ranksep=0.3;size="7,9.3";node[shape=box,style="rounded,filled",fillcolor="#EEF3F9",color="#16365C",fontname="Helvetica",fontsize=11,margin="0.06,0.03"];edge[color="#7F8FA6",arrowsize=0.6];']
for i in IDS:
    c='#C00000' if i in CRIT else '#16365C'; f='#FBE3E3' if i in CRIT else '#EEF3F9'
    dot.append(f'"{i}" [label="{i}\\n{TE[i]:.1f} d",color="{c}",fillcolor="{f}"];')
for m,nm,pr in MS: dot.append(f'"{m}" [label="{m}",shape=diamond,fillcolor="#C00000",fontcolor=white,color="#C00000"];')
for i in IDS:
    for p in PRED[i]: dot.append(f'"{p}"->"{i}"'+(' [color="#C00000",penwidth=1.6]' if (p in CRIT and i in CRIT and abs(EF[p]-ES[i])<1e-9) else '')+';')
for m,nm,pr in MS:
    for p in pr: dot.append(f'"{p}"->"{m}" [style=dashed];')
dot.append('}'); open(os.path.join(HERE,'network-diagram.dot'),'w').write('\n'.join(dot))
try:
    subprocess.run(['dot','-Tpng','-Gdpi=200',os.path.join(HERE,'network-diagram.dot'),'-o',f'{OUT}/network-diagram.png'],check=True)
    subprocess.run(['dot','-Tsvg',os.path.join(HERE,'network-diagram.dot'),'-o',f'{OUT}/network-diagram.svg'],check=True)
except FileNotFoundError:
    print('Graphviz (dot) not found: install it from graphviz.org, or open network-diagram.dot in an online Graphviz viewer')
# ---- resource histogram
import numpy as np
days=int(LEVELED)+2; dem=np.zeros(days)
for i in IDS:
    for d in range(int(ES[i]),int(math.ceil(EF[i]))): dem[d]+=1
fig,(a1,a2)=plt.subplots(2,1,figsize=(8,4.2),sharex=True)
a1.bar(range(days),dem*100,width=1,color='#F58518'); a1.axhline(100,color='#C00000',lw=1); a1.set_ylabel('Units (%)',fontsize=7); a1.set_title(f'Before levelling: tasks start as early as the dependencies allow (peak {int(dem.max()*100)}% of one person)',fontsize=8)
lv=np.zeros(days)
for i in IDS:
    for d in range(int(S[i]),int(math.ceil(F[i]-1e-9))): lv[d]=100
a2.bar(range(days),lv,width=1,color='#4C78A8'); a2.axhline(100,color='#C00000',lw=1); a2.set_ylabel('Units (%)',fontsize=7); a2.set_title('After levelling: one task at a time, never above 100%',fontsize=8); a2.set_xlabel('Working day from project start',fontsize=7)
for a in (a1,a2): a.tick_params(labelsize=7); [s.set_visible(False) for k,s in a.spines.items() if k in('top','right')]
fig.tight_layout(); fig.text(0.99,0.004,STAMP,ha='right',va='bottom',fontsize=7,color='#555555'); fig.savefig(f'{OUT}/resource-histogram.png',dpi=200); fig.savefig(f'{OUT}/resource-histogram.svg'); plt.close(fig)
print('peak',dem.max(),'days<=100%?', (lv<=100).all())
