#!/usr/bin/env python3
"""Rebuild the two English diagrams for the NVIDIA retrospective (stdlib only)."""
from html import escape
from pathlib import Path
import textwrap

OUT = Path(__file__).resolve().parents[1] / '_includes/charts/nvidia-pivots/en'
PURPLE = '#7563ff'

def start(number, title, description, height):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" class="chart" viewBox="0 0 1200 {height}" role="img" aria-labelledby="nv{number}-title nv{number}-desc">',
            f'<title id="nv{number}-title">{escape(title)}</title>',
            f'<desc id="nv{number}-desc">{escape(description)}</desc>',
            '<defs><marker id="nv'+str(number)+'-arrow" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10" fill="'+PURPLE+'"/></marker></defs>',
            '<g font-family="system-ui, -apple-system, sans-serif" fill="currentColor">']

def text(parts, x, y, value, size=22, bold=False, accent=False):
    parts.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" font-weight="{650 if bold else 400}"'+(' class="accent-text" fill="'+PURPLE+'"' if accent else '')+'>'+escape(value)+'</text>')

def box(parts, x, y, w, h, title, body, accent=False):
    parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{PURPLE}" fill-opacity="0.07" stroke="{PURPLE if accent else "currentColor"}" stroke-width="2"/>')
    titles=textwrap.wrap(title, int(w/14))
    for i,line in enumerate(titles):text(parts,x+w/2,y+32+28*i,line,23,True,accent)
    yy=y+40+len(titles)*28
    for para in body:
        for line in textwrap.wrap(para,int((w-28)/11)):
            text(parts,x+w/2,yy,line,20)
            yy+=27
        yy+=9

def arrow(parts, number, x1,y1,x2,y2,both=False):
    parts.append(f'<path d="M{x1},{y1} L{x2},{y2}" fill="none" stroke="{PURPLE}" stroke-width="3" marker-end="url(#nv{number}-arrow)"'+(f' marker-start="url(#nv{number}-arrow)"' if both else '')+'/>')

def save(number,parts):
    (OUT/f'fig{number}.svg').write_text('\n'.join(parts+['</g></svg>'])+'\n')

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    p=start(1,'Two organizational structures','Schematic: a divisional hierarchy filters frontline signals through management layers. NVIDIA under Huang uses many direct reports, shared mission-based teams and T5T emails to connect frontline observations with leadership.',840)
    text(p,300,45,'Conventional divisional hierarchy',28,True)
    text(p,900,45,'NVIDIA under Huang',28,True,True)
    p.append('<path d="M600,65 V795" stroke="currentColor" stroke-opacity="0.25" stroke-dasharray="8 9"/>')
    box(p,175,90,250,90,'CEO',[])
    arrow(p,1,300,185,300,225)
    box(p,45,240,240,105,'Business unit A',[])
    box(p,315,240,240,105,'Business unit B',[])
    p.append(f'<path d="M165,350 V380 H435 V350 M300,380 V413" fill="none" stroke="{PURPLE}" stroke-width="3" marker-end="url(#nv1-arrow)"/>')
    box(p,65,430,470,130,'Directors and managers',['Multiple layers filter information'])
    arrow(p,1,300,565,300,605)
    box(p,65,625,470,145,'Frontline engineering and R&D',['Separate P&L priorities; slower coordination across divisions'])
    box(p,655,90,490,170,'CEO and 50–60 direct reports',['Group discussions share context; few private one-on-one briefings'],True)
    arrow(p,1,900,280,900,350,True)
    box(p,655,370,490,170,'“The mission is the boss”',['Shared chip, systems and software teams; resources regroup around missions'],True)
    arrow(p,1,900,560,900,605,True)
    box(p,655,625,490,145,'Top-5 Things (T5T) emails',['Frontline observations reach leadership through a direct channel'],True)
    text(p,600,817,'Conceptual comparison based on the article; not an exhaustive organization chart.',18)
    save(1,p)
    p=start(2,'Four pivots in NVIDIA’s evolution','Four stages: survive NV2 through Direct3D; broaden GPU computing with CUDA; leave phone basebands and focus on AI; acquire Mellanox and extend computing to the data-center scale.',880)
    text(p,600,48,'Four pivots across 33 years',32,True)
    cards=[
        ('1 · Survive the graphics crisis',['Acknowledge the NV2 failure','Switch to Direct3D','Six-month engineering cadence','Define the GPU category']),
        ('2 · Generalize GPU computing',['Unified shader architecture','CUDA in consumer GPUs','Invest ahead of revenue','Enable the deep-learning boom']),
        ('3 · Retreat and refocus',['Exit phone basebands','Deepen cuDNN capabilities','Introduce Tensor Cores','Co-design hardware and software']),
        ('4 · Build data-center systems',['Acquire Mellanox','High-speed rack interconnects','Physical AI and large biological models','The data center is the computer'])]
    for i,(title,body) in enumerate(cards):
        x=25+i*295
        box(p,x,100,265,500,title,body,i%2==1)
        if i<3:arrow(p,2,x+270,345,x+287,345)
    arrow(p,2,70,658,1125,658)
    text(p,600,713,'The unit of computing expands',28,True)
    text(p,600,752,'From a 3D accelerator to a high-speed cluster of thousands of GPUs',23)
    p.append(f'<rect x="55" y="785" width="1090" height="65" rx="12" fill="{PURPLE}" fill-opacity="0.08"/>')
    text(p,600,825,'Full-stack software + rapid iteration + the discipline to abandon a failed path',23,True,True)
    save(2,p)

if __name__=='__main__':
    main()
