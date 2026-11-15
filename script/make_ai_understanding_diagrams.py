#!/usr/bin/env python3
"""Generate theme-aware conceptual diagrams for AI and scientific understanding."""
from html import escape
from pathlib import Path
import textwrap

OUT = Path(__file__).resolve().parents[1] / '_includes/charts/ai-understanding/en'
COLOR = '#7563ff'

def start(n, title, desc, height):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" class="chart" viewBox="0 0 1200 {height}" role="img" aria-labelledby="ai{n}-title ai{n}-desc">',
            f'<title id="ai{n}-title">{escape(title)}</title><desc id="ai{n}-desc">{escape(desc)}</desc>',
            f'<defs><marker id="ai{n}-arrow" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9" fill="{COLOR}"/></marker></defs>',
            '<g font-family="system-ui, -apple-system, sans-serif" fill="currentColor">']

def text(p,x,y,s,size=22,bold=False,accent=False):
    p.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" font-weight="{650 if bold else 400}"'+(f' class="accent-text" fill="{COLOR}"' if accent else '')+'>'+escape(s)+'</text>')

def box(p,x,y,w,h,title,body):
    p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{COLOR}" fill-opacity="0.08" stroke="{COLOR}" stroke-width="2"/>')
    yy=y+33
    for line in textwrap.wrap(title,int(w/14)):
        text(p,x+w/2,yy,line,24,True,True);yy+=29
    yy+=13
    for para in body:
        for line in textwrap.wrap(para,int((w-35)/11)):
            text(p,x+w/2,yy,line,20);yy+=27
        yy+=12

def arrow(p,n,path,dashed=False):
    p.append(f'<path d="{path}" stroke="{COLOR}" stroke-width="3" fill="none" marker-end="url(#ai{n}-arrow)"'+(' stroke-dasharray="8 8"' if dashed else '')+'/>')

def save(n,p):
    (OUT/f'fig{n}.svg').write_text('\n'.join(p+['</g></svg>'])+'\n')

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    p=start(1,'Recipes and explanations','A qualitative map: empirical craft develops practical capability before theory. AI expands that capability; extracting compact explanations from models is a further scientific task. Positions are conceptual, not measurements.',870)
    text(p,600,40,'Prescriptive knowledge (λ): recipes, prediction and control',26,True)
    arrow(p,1,'M85,770 L85,75')
    arrow(p,1,'M85,770 L1155,770')
    box(p,135,570,345,155,'Empirical craft',['Fire, metallurgy and early steam engines'])
    box(p,185,335,390,170,'Engineering before theory',['Surfactant flooding and early pharmaceuticals'])
    box(p,135,95,405,170,'AI-driven empirical discovery',['Accurate predictions; causal explanations may lag'])
    box(p,745,395,400,170,'Scientific theory',['Thermodynamics and pore-scale multiphase flow'])
    box(p,745,95,400,170,'Understanding from models',['Distill compact, testable causal relations'])
    arrow(p,1,'M310,565 L355,515')
    arrow(p,1,'M350,330 L330,275')
    arrow(p,1,'M580,425 L735,475')
    text(p,657,398,'Theory catches up',18)
    arrow(p,1,'M550,200 L735,200')
    text(p,645,132,'Reverse',20,True,True)
    text(p,645,160,'distillation',20,True,True)
    arrow(p,1,'M945,385 L945,275',True)
    text(p,620,817,'Propositional knowledge (Ω): causal laws and compact explanations',25,True)
    text(p,620,851,'Conceptual positions only; no quantitative scale is implied.',17)
    save(1,p)
    p=start(2,'Two black boxes, two paths','Observations of nature train an AI model. Direct use supplies practical recipes; studying the model through symbolic regression and interpretability may yield compact explanations.',850)
    text(p,600,48,'From predicting nature to understanding models',30,True)
    box(p,30,165,310,465,'First black box: nature',['Physical and biological dynamics','High-dimensional, noisy and coupled','Physical experiments are costly and often irreversible','Nature enacts its own laws'])
    box(p,440,165,330,465,'Second black box: AI',['Learned representations and model parameters','Reversible virtual probes','Information joined across scales','Candidate recipes and predictions'])
    arrow(p,2,'M345,390 L430,390')
    text(p,387,355,'Learn',20,True,True)
    box(p,875,120,300,235,'Direct use',['Benefit: useful recipes and rapid predictions','Limit: unfamiliar conditions may cause failure'])
    box(p,875,430,300,235,'Reverse distillation',['Symbolic regression and mechanistic interpretability','Goal: compact, composable explanations'])
    arrow(p,2,'M780,285 L865,285')
    arrow(p,2,'M780,535 L865,535')
    text(p,600,742,'A new scientific task',27,True)
    text(p,600,782,'Study learned models, extract explanations, and test them against nature.',24)
    text(p,600,821,'A proposed research workflow, not a guarantee that every model is causally correct.',18)
    save(2,p)

if __name__=='__main__':
    main()
