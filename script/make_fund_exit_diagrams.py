#!/usr/bin/env python3
"""Translate the three conceptual figures in the fund-exits article to SVG.

    python3 script/make_fund_exit_diagrams.py

The Chinese edition keeps the original WeChat PNGs under
assets/img/posts/fund-exits-and-evidence-maturity/. These English versions
preserve the original relationships and caveats, with theme-aware text and
outlines. Figures are schematic, not numerical timelines or measured effects.
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "_includes/charts/fund-exits/en"
PURPLE = "#634bff"
PALE = "#ad9cff"
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Arial,sans-serif"


def text(x, y, label, size=28, anchor="middle", colour="currentColor",
         weight=400):
    return (f'<text x="{x}" y="{y}" font-size="{size}" '
            f'text-anchor="{anchor}" font-weight="{weight}" '
            f'fill="{colour}">{escape(label)}</text>')


def box(x, y, w, h, fill="none", stroke=PALE):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" '
            f'rx="16" fill="{fill}" stroke="{stroke}" stroke-width="2.5"/>')


def line(x1, y1, x2, y2, colour="currentColor", dash=False):
    dashed = ' stroke-dasharray="10 9"' if dash else ""
    return (f'<path d="M{x1} {y1} L{x2} {y2}" fill="none" '
            f'stroke="{colour}" stroke-width="3"{dashed}/>')


def arrow(x1, y1, x2, y2, colour="currentColor", both=False):
    result = [line(x1, y1, x2, y2, colour)]
    if y1 == y2:
        result.append(f'<path d="M{x2-14} {y2-10} L{x2} {y2} '
                      f'L{x2-14} {y2+10}" fill="none" stroke="{colour}" '
                      'stroke-width="3"/>')
        if both:
            result.append(f'<path d="M{x1+14} {y1-10} L{x1} {y1} '
                          f'L{x1+14} {y1+10}" fill="none" stroke="{colour}" '
                          'stroke-width="3"/>')
    else:
        result.append(f'<path d="M{x2-11} {y2-16} L{x2} {y2} '
                      f'L{x2+11} {y2-16}" fill="none" stroke="{colour}" '
                      'stroke-width="3"/>')
    return "\n".join(result)


def figure1():
    out = [text(90, 148, "Fund life", anchor="start"),
           text(610, 67, "Exit pressure", 26),
           text(860, 112, "Evidence threshold", 26),
           line(610, 100, 610, 565, PURPLE, True),
           line(860, 140, 860, 565, PALE, True),
           box(90, 180, 400, 82, PURPLE, PURPLE),
           box(490, 180, 510, 82, PALE, PALE),
           text(290, 231, "Investment period", 30, colour="white"),
           text(745, 231, "Exit period", 30, colour="#17132d"),
           arrow(90, 290, 1010, 290),
           text(90, 370, "Drug development", anchor="start"),
           box(90, 400, 180, 82), box(280, 400, 180, 82),
           box(470, 400, 380, 82, PURPLE, PURPLE),
           box(860, 400, 140, 82, PALE, PALE),
           text(180, 451, "Discovery", 26),
           text(370, 451, "Preclinical", 26),
           text(660, 451, "Clinical", 30, colour="white"),
           text(930, 451, "Market", 27, colour="#17132d"),
           arrow(90, 510, 1010, 510),
           arrow(610, 580, 860, 580, PURPLE, True),
           text(735, 632, "Horizon mismatch", 28)]
    return out


def figure2():
    return [text(650, 78, "Direction of risk transfer", 28),
            box(50, 260, 220, 110, PURPLE, PURPLE),
            text(160, 326, "Capital exit", 29, colour="white"),
            arrow(280, 315, 333, 315, PURPLE),
            box(350, 260, 260, 110, stroke=PURPLE),
            text(480, 308, "Incomplete", 28),
            text(480, 344, "validation", 28),
            line(610, 315, 655, 315, PURPLE),
            line(655, 190, 655, 470, PURPLE),
            arrow(655, 190, 705, 190, PURPLE),
            arrow(655, 470, 705, 470, PURPLE),
            box(720, 120, 320, 140),
            text(880, 174, "Public sector", 30),
            text(880, 211, "Research funding and", 23),
            text(880, 241, "public institutions", 23),
            box(720, 400, 320, 140),
            text(880, 456, "Patients", 30),
            text(880, 502, "Waiting time and costs", 23),
            text(540, 606, "When commercial follow-on financing does not", 25),
            text(540, 641, "cover the necessary validation", 25)]


def figure3():
    out = [box(60, 80, 410, 160),
           text(265, 145, "One large project", 30),
           text(265, 194, "+ short fund life", 30),
           arrow(265, 260, 265, 325, PURPLE),
           text(265, 380, "Forced early exit", 29),
           box(550, 60, 470, 350, stroke=PURPLE),
           text(785, 110, "Diversification + longer holding", 25)]
    for row in range(2):
        for col in range(3):
            x, y = 590 + col * 135, 150 + row * 100
            fill = PURPLE if row == 0 else PALE
            colour = "white" if row == 0 else "#17132d"
            out += [box(x, y, 120, 76, fill, fill),
                    text(x + 60, y + 31, "Drug", 22, colour=colour),
                    text(x + 60, y + 59, "candidate", 22, colour=colour)]
    out += [text(785, 380, "Long-horizon capital pool", 26),
            box(110, 475, 390, 95, PURPLE, PURPLE),
            box(580, 475, 390, 95, PURPLE, PURPLE),
            text(305, 533, "Extend the horizon", 29, colour="white"),
            text(775, 533, "Diversify assets", 29, colour="white"),
            text(540, 629, "The two choices can be adjusted separately; right: a combined illustration", 22)]
    return out


FIGURES = [
    (figure1, "Fund and evidence timelines",
     "Schematic exit pressure before a particular evidence threshold. "
     "Positions do not represent fixed stages or actual durations."),
    (figure2, "Conditional transfer of validation risk",
     "If commercial follow-on financing leaves necessary validation unfunded, "
     "the public sector may fund research and patients may bear extra waiting "
     "time and costs. These are conditional pathways."),
    (figure3, "Longer horizons and diversification are separate choices",
     "A concentrated, short-horizon case is compared with a combined "
     "diversified, longer-holding design. The right panel is not the "
     "specific mega-fund structure in the cited paper."),
]


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for number, (draw, title, description) in enumerate(FIGURES, 1):
        label = f"fund-exits-fig{number}"
        svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 680" '
               f'class="chart" role="img" aria-labelledby="{label}-title {label}-desc" '
               f'style="font-family:{FONT}">',
               f'<title id="{label}-title">{escape(title)}</title>',
               f'<desc id="{label}-desc">{escape(description)}</desc>',
               *draw(), "</svg>"]
        path = OUTPUT / f"fig{number}.svg"
        path.write_text("\n".join(svg) + "\n", encoding="utf-8")
        print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
