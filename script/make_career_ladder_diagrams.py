#!/usr/bin/env python3
"""Generate theme-aware conceptual diagrams for technology displacement and career ladders."""
from html import escape
from pathlib import Path
import textwrap

OUT = Path(__file__).resolve().parents[1] / '_includes/charts/career-ladder/en'
COLOR = '#7563ff'

def start(n, title, desc, height):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" class="chart" viewBox="0 0 1200 {height}" role="img" aria-labelledby="career{n}-title career{n}-desc">',
            f'<title id="career{n}-title">{escape(title)}</title><desc id="career{n}-desc">{escape(desc)}</desc>',
            f'<defs><marker id="career{n}-arrow" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9" fill="{COLOR}"/></marker></defs>',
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
    p.append(f'<path d="{path}" stroke="{COLOR}" stroke-width="3" fill="none" marker-end="url(#career{n}-arrow)"'+(' stroke-dasharray="8 8"' if dashed else '')+'/>')

def save(n,p):
    (OUT/f'fig{n}.svg').write_text('\n'.join(p+['</g></svg>'])+'\n')

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    p=start(1,'Two employment ledgers','Technology can expand aggregate demand and employment while displacing incumbent workers. New entrants may capture opportunities that incumbents struggle to reach.',800)
    text(p,600,45,'Employment growth and individual losses can coexist',29,True)
    box(p,25,265,280,265,'New technology',['Lower costs for existing tasks','Old production constraints loosen'])
    box(p,410,105,350,215,'Incumbent workers',['Specialized skills lose value','Retraining and transition costs'])
    box(p,840,105,335,215,'Individual career outcomes',['Lower pay or occupational status','Exit from the labor force'])
    box(p,410,435,350,215,'New entrants',['New tools as the starting point','Respond to emerging demand'])
    box(p,840,435,335,215,'Aggregate employment',['New occupations expand','Total jobs can increase'])
    arrow(p,1,'M315,320 L400,235')
    arrow(p,1,'M315,470 L400,530')
    arrow(p,1,'M770,215 L830,215')
    arrow(p,1,'M770,545 L830,545')
    text(p,600,727,'More jobs overall do not guarantee recovery for the workers displaced.',25,True)
    text(p,600,773,'Conceptual pathways drawn from the article’s historical examples.',18)
    save(1,p)
    p=start(2,'The apprenticeship ladder under AI','A conceptual contrast between earlier automation and generative AI: codified junior tasks may be automated while experienced judgment is complemented. Preserving supervised routes into expertise remains important.',970)
    text(p,300,48,'Earlier automation',29,True)
    text(p,900,48,'Generative AI: a possible reversal',27,True,True)
    p.append('<path d="M600,75 V830" stroke="currentColor" stroke-opacity="0.3" stroke-dasharray="8 8"/>')
    box(p,40,95,520,175,'Tasks being automated',['Standardized physical actions and routine clerical processes'])
    box(p,640,95,520,175,'Tasks being automated',['Codified knowledge: routine code, drafts and basic analysis'])
    arrow(p,2,'M300,280 L300,320')
    arrow(p,2,'M900,280 L900,320')
    box(p,40,335,520,190,'Experienced incumbents',['Existing craft skills lose value','Costly adjustment to new tools and routines'])
    box(p,640,335,520,190,'Experienced practitioners',['Tacit judgment can complement AI','Agents extend productive capacity'])
    box(p,40,570,520,190,'New entrants',['Familiarity with new tools can help','Access to expanding clerical and technical roles'])
    box(p,640,570,520,190,'Entry-level workers',['Training overlaps with codifiable tasks','Some hiring pathways narrow'])
    text(p,600,827,'Rebuild the apprenticeship ladder',28,True)
    text(p,600,872,'Supervised validation of AI outputs, edge-case investigation and real-world feedback',23)
    text(p,600,923,'A proposed mechanism—not a universal rule or a causal estimate.',20)
    save(2,p)

if __name__=='__main__':
    main()
