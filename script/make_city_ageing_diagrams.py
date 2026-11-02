#!/usr/bin/env python3
"""Generate English SVG translations of the two urban-ageing diagrams.

    python3 script/make_city_ageing_diagrams.py

Chinese originals are retained in assets/img/posts/the-ageing-of-cities/.
These are conceptual diagrams, not data plots or empirically fitted curves.
The SVGs are inlined so currentColor follows the site's light/dark theme.
"""
from html import escape
from pathlib import Path
import textwrap

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "_includes/charts/city-ageing/en"
PURPLE, PALE, DARK = "#634bff", "#ad9cff", "#25203f"
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Arial,sans-serif"


def text(x, y, value, size=26, anchor="middle", colour="currentColor",
         weight=400, accent=False):
    css = ' class="accent-text"' if accent else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" '
            f'text-anchor="{anchor}" fill="{colour}" font-weight="{weight}"{css}>'
            f'{escape(value)}</text>')


def box(x, y, w, h, fill="none", stroke="currentColor", opacity=1):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" '
            f'fill="{fill}" stroke="{stroke}" stroke-opacity="{opacity}" '
            'stroke-width="2.5"/>')


def path(d, colour="currentColor", width=4, dash=False):
    dashed = ' stroke-dasharray="12 9"' if dash else ""
    return (f'<path d="{d}" fill="none" stroke="{colour}" '
            f'stroke-width="{width}"{dashed}/>')


def arrow(x1, y, x2, colour=PURPLE):
    return [path(f"M{x1} {y} H{x2}", colour),
            f'<path d="M{x2-18} {y-10} L{x2} {y} L{x2-18} {y+10} Z" '
            f'fill="{colour}"/>']


def curves():
    out = [text(35, 38, "System throughput and cost", 25, "start", weight=600),
           path("M125 80 V620 H1110", width=4),
           '<path d="M115 88 L125 62 L135 88 Z" fill="currentColor"/>',
           '<path d="M1098 610 L1125 620 L1098 630 Z" fill="currentColor"/>',
           path("M660 100 V620", PURPLE, 3, True),
           path("M145 570 C330 250 465 175 660 270 C850 330 1005 410 1080 490",
                PURPLE, 6),
           path("M145 590 C395 540 555 435 660 270 C805 60 980 80 1075 145",
                "currentColor", 6),
           path("M660 270 C785 175 935 170 1070 185", PALE, 6, True),
           '<circle cx="660" cy="270" r="11" fill="#634bff" '
           'stroke="currentColor" stroke-width="3"/>',
           text(380, 165, "Superlinear", 28, colour=PURPLE, weight=600, accent=True),
           text(380, 201, "innovation output", 28, colour=PURPLE, weight=600, accent=True),
           text(948, 64, "Physical depreciation", 25, weight=600),
           text(948, 96, "and maintenance costs", 25, weight=600),
           text(930, 242, "Autophagic clearance and", 24, colour=PURPLE, accent=True),
           text(930, 273, "spatial reprogramming", 24, colour=PURPLE, accent=True),
           box(475, 355, 370, 82, PURPLE, PURPLE),
           text(660, 389, "Structural rigidity:", 26, colour="white", weight=600),
           text(660, 422, "point for intervention", 26, colour="white", weight=600),
           box(205, 530, 350, 65, fill="var(--bg, #fcfcfa)", stroke=PALE),
           text(380, 556, "Growth: innovation", 23, colour=PURPLE, weight=600, accent=True),
           text(380, 584, "covers depreciation", 23, colour=PURPLE, weight=600, accent=True),
           box(770, 530, 320, 65, DARK, DARK),
           text(930, 556, "Ageing: maintenance", 23, colour="white", weight=600),
           text(930, 584, "consumes the surplus", 23, colour="white", weight=600),
           text(625, 700, "Urban evolution and accumulation of built stock", 28, weight=600)]
    return out


ROWS = [
    ("Visible ageing: skin and matrix",
     "Collagen crosslinking; impaired epidermal barrier",
     "Façade carbonation; locked surfaces and utility corridors",
     "Peeling walls; irreversibly crowded shallow subsurface"),
    ("Vascular stiffening and mitochondrial dysfunction",
     "Blocked microcirculation; lower energy conversion efficiency",
     "Encrusted water networks; carbon- and energy-intensive grids",
     "Flooding and pipe bursts; metabolic waste accumulation"),
    ("Synaptic decline and dulled sensation",
     "Impaired signal transmission; delayed stress responses",
     "Infrastructure blind spots; rigid bureaucratic approvals",
     "Local risks fail to travel upwards; delayed policy responses"),
    ("Disabled macroautophagy and accumulated senescent cells",
     "Zombie cells persist; chronic inflammation",
     "Idle factories and zombie firms resist clearance",
     "Central land is occupied; municipal funds keep draining"),
    ("Epigenetic lock-in and stem cell exhaustion",
     "Silenced repair genes; depleted regenerative capacity",
     "Single-use zoning locks; lost niches for experimentation",
     "Fragmented ownership and NIMBYism; youth and innovation leave"),
]


def panel(x, y, title, detail, fill="none", stroke="currentColor",
          colour="currentColor", detail_colour=PURPLE):
    headings = textwrap.wrap(title, 41)
    details = textwrap.wrap(detail, 46)
    height = len(headings) * 30 + 8 + len(details) * 27
    baseline = y + (140 - height) / 2 + 25
    out = [box(x, y, 600, 140, fill, stroke)]
    for value in headings:
        out.append(text(x + 300, baseline, value, 25, colour=colour, weight=600))
        baseline += 30
    baseline += 8
    for value in details:
        out.append(text(x + 300, baseline, value, 22, colour=detail_colour,
                        accent=detail_colour == PURPLE))
        baseline += 27
    return out


def comparison():
    out = [box(40, 25, 600, 80, DARK, DARK),
           box(800, 25, 600, 80, PURPLE, PURPLE),
           text(340, 60, "Biological ageing mechanisms", 29, colour="white", weight=600),
           text(340, 91, "(hallmarks)", 24, colour="white"),
           text(1100, 77, "Urban system decline", 30, colour="white", weight=600)]
    for index, (left, left_detail, right, right_detail) in enumerate(ROWS):
        y = 140 if index == 0 else 345 + (index - 1) * 155
        out += panel(40, y, left, left_detail, stroke=PALE if index == 0 else "currentColor")
        out += arrow(650, y + 70, 785,
                     PURPLE if index == 0 else "currentColor")
        fill = "none" if index == 0 else PALE if index < 3 else PURPLE if index == 3 else DARK
        colour = "currentColor" if index == 0 else "#17132d" if index < 3 else "white"
        detail_colour = PURPLE if index == 0 else "#17132d" if index < 3 else "white" if index == 3 else PALE
        out += panel(800, y, right, right_detail, fill,
                     PURPLE if index == 0 else "currentColor", colour, detail_colour)
    out += [path("M40 313 H475", dash=True, width=2),
            path("M965 313 H1400", dash=True, width=2),
            text(720, 321, "Deep functional ageing", 28, weight=600)]
    return out


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    specs = [
        (1200, 760, curves, "Innovation, depreciation and urban ageing",
         "Conceptual curves of innovation output, maintenance costs and an intervention "
         "pathway. There are no measured time or cost scales."),
        (1440, 1000, comparison, "Biological ageing and urban decline",
         "An analogy between visible ageing and four functional mechanisms in organisms "
         "and urban systems: vascular, neural, autophagic and epigenetic decline."),
    ]
    for number, (width, height, draw, title, description) in enumerate(specs, 1):
        label = f"city-ageing-fig{number}"
        svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
               f'class="chart" role="img" aria-labelledby="{label}-title {label}-desc" '
               f'style="font-family:{FONT}">',
               f'<title id="{label}-title">{escape(title)}</title>',
               f'<desc id="{label}-desc">{escape(description)}</desc>',
               *draw(), "</svg>"]
        path_out = OUTPUT / f"fig{number}.svg"
        path_out.write_text("\n".join(svg) + "\n", encoding="utf-8")
        print(path_out.relative_to(ROOT))


if __name__ == "__main__":
    main()
