"""Coordinates for the drawings only. See seam.py for the exact diary."""
from pathlib import Path
from near_figures import canvas, dot, finish
from other_end_figures import GRID, INK, RUST, TEAL, path, text
from seam import A, B, LO, HI, arrangement, first

Z = float((LO+HI)/2)
E, D = 7*Z-2, 7-24*Z


def dates():
    svg = canvas(126, 'First receipts',
                 'The same twenty-four customers have first dates one to '
                 'twenty-four and thirty-two to fifty-five.')
    cells = {i: point for i, _, point, _ in arrangement(55)}
    for y, name in ((21, 'Name i'), (62, 'Edge'), (108, 'Inside')):
        svg.append(text(4, y, name, 'start', size=17))
    for j in range(B):
        x = 88+j*26.5
        i = j+A
        svg.append(text(x, 21, i, size=16))
        svg.append(path([(x, 68), (x, 89)], GRID, 2))
        for y, strict, hue in ((62, False, TEAL), (108, True, RUST)):
            svg.append(text(x, y, first(cells[i], strict), color=hue, size=17))
    return finish(svg)


def board():
    svg = canvas(122, 'Same colouring, two conventions',
                 'A ray passes along a horizontal joint. All closed squares '
                 'along the joint touch it. No square interior does.')
    for offset, name in ((6, 'Keep the edges'), (378, 'Remove the edges')):
        svg.append(text(offset+165, 20, name))
        gap = 0 if offset == 6 else 4
        for i in range(11):
            for j in range(2):
                col = TEAL if (i+j) % 2 else '#e0eded'
                x, y = offset+30*i+gap, 45+30*j+gap
                svg.append(f'<rect x="{x}" y="{y}" width="{30-2*gap}" '
                           f'height="{30-2*gap}" fill="{col}"/>')
        svg.append(path([(offset, 75), (offset+330, 75)], RUST, 3))
        svg.append(path([(offset+319, 68), (offset+330, 75), (offset+319, 82)], RUST, 3))
    return finish(svg)


def split():
    svg = canvas(112, 'One gap, two dates',
                 'Mark N plus k is strictly inside the gap from k to k plus a.')
    x = 64+592*(E-D)/E
    for l, r, hue, name in ((64, x, TEAL, 'e − d'), (x, 656, RUST, 'd')):
        svg.append(path([(l, 57), (r, 57)], hue, 4))
        svg.append(text((l+r)/2, 31, name, color=hue))
    for t, label in ((64, 'k'), (x, 'N + k'), (656, 'k + a')):
        svg.append(dot(t, 57, 7, INK))
        svg.append(text(t, 92, label))
    return finish(svg)


def pins():
    svg = canvas(164, 'Taut, short and slack',
                 'The three distances are nine, ten minus e and nine minus '
                 'e plus d. A break skips the middle of the scale.')
    for j, (label, desc, delta) in enumerate((
            ('Visit 24', '9', 0), ('Visit 31', '10 − e', 1-E), ('Visit 55', '9 − e + d', D-E))):
        y = 27+52*j
        x = 370+14000*(delta if delta <= 0 else delta-0.95)
        svg.append(text(5, y+6, label, 'start'))
        svg.append(text(115, y+6, desc, 'start'))
        svg.append(path([(242, y), (473, y)], GRID, 2))
        svg.append(path([(499, y), (705, y)], GRID, 2))
        for cut in (482, 491):
            svg.append(path([(cut-3, y+6), (cut+3, y-6)], INK, 1.5))
        svg.append(path([(370, y-15), (370, y+15)], INK, 2))
        svg.append(dot(x, y, 5, (INK, RUST, TEAL)[j]))
    return finish(svg)


FIGURES = {'dates': dates, 'board': board, 'split': split, 'pin': pins}

if __name__ == '__main__':
    paper = Path(__file__).resolve().parents[1]/'paper'
    for name, draw in FIGURES.items():
        (paper/f'seam-{name}.svg').write_text(draw())
