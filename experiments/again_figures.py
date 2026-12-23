"""Four readings. Fractions locate the interval ends before conversion to ink."""
from fractions import Fraction as F
from pathlib import Path

from again import columns
from near_figures import canvas, dot, finish
from other_end_figures import GRID, INK, RUST, TEAL, path, text


def chain():
    svg = canvas(112, 'One question for either column',
                 'The steps alternate between the two marks. Each link is '
                 'labelled with its column and the common first coordinate.')
    left, right = columns()
    order = (0, 1, 9, 2, 8, 3, 7, 4, 6, 5)
    for i, (j, k) in enumerate(zip(order, order[1:])):
        col, tag = (left, 'L') if i % 2 else (right, 'R')
        assert col[j] == col[k]
        x = 36+72*i
        svg.append(path([(x, 66), (x+72, 66)], INK, 2))
        svg.append(text(x+36, 26, f'{tag} {col[j]}', size=17))
    for i, k in enumerate(order):
        x = 36+72*i
        svg.append(dot(x, 66, 19, TEAL if 1 <= k <= 5 else RUST))
        svg.append(text(x, 73, k, color='white', size=20))
    return finish(svg)


def ends():
    svg = canvas(168, 'The first shared reading',
                 'At four a gap, at five an overlap. Only the nearest ends '
                 'are shown on a common scale relative to each midpoint.')
    x = lambda u: 400+2000*float(u)
    for i, n in enumerate((4, 5)):
        m = 3*(1-F(n, n+1)**2)-F(12, n+8)
        y = 32+i*65
        svg.append(text(8, y+6, f'Day {n}', 'start'))
        svg.append(path([(x(0), y-25), (x(0), y+25)], GRID))
        for sign, hue in ((-1, TEAL), (1, RUST)):
            end = x(sign*m)
            svg.append(path([(x(sign*F(14, 100)), y+sign*7), (end, y+sign*7)], hue, 5))
            svg.append(path([(end, y+sign*7-9), (end, y+sign*7+9)], hue, 3))
            svg.append(dot(end, y+sign*7, 5, hue))
    svg.append(path([(120, 135), (680, 135)], GRID))
    for p, label in ((-8, '−0.08'), (0, '0'), (8, '+0.08')):
        a = x(F(p, 100))
        svg.append(path([(a, 131), (a, 139)]))
        svg.append(text(a, 160, label, size=17))
    return finish(svg)


def tickets():
    svg = canvas(145, 'The shared ticket rule',
                 'Withheld gives eight white, six grey, four black. Delivered '
                 'gives four white, six grey, eight black. Totals are equal.')
    for i, label in enumerate(('White', 'Grey', 'Black')):
        svg.append(text(220+182*i, 21, label, size=17))
    for i, label in enumerate(('Withheld', 'Delivered')):
        y = 56+46*i
        svg.append(text(8, y+6, label, 'start'))
        for col, count in enumerate(((8, 6, 4), (4, 6, 8))[i]):
            x = 152+182*col
            for j in range(8):
                svg.append(dot(x+16*j, y, 6, (TEAL, '#566f7e', INK)[col]
                               if j < count else '#e2eaec'))
            svg.append(text(x+138, y+6, count, size=17))
    return finish(svg)


def pins():
    svg = canvas(168, 'Which pin was it?',
                 'Pins every twelve strips from 28 through 136. The stations '
                 'stand at 82 and 88. Names decrease by one along the walk.')
    x = lambda q: 116+5*(q-28)
    svg.append(path([(86, 60), (690, 60)], GRID, 2))
    for y, label in ((24, 'Strip'), (99, 'Name')):
        svg.append(text(5, y, label, 'start', size=17))
    for j in range(-4, 6):
        q = 88-12*j
        svg.append(text(x(q), 24, q))
        svg.append(dot(x(q), 60, 7, INK))
        svg.append(text(x(q), 99, str(j).replace('-', '−')))
    for q, side in ((82, -1), (88, 1)):
        svg.append(path([(x(q), 107 if q == 88 else 69), (x(q), 119), (x(q)+side*19, 137)], RUST, 2))
        svg.append(text(x(q)+side*27, 154, f'Station {q}',
                        'start' if side > 0 else 'end', RUST, 17))
    return finish(svg)


FIGURES = {'path': chain, 'ends': ends, 'tickets': tickets, 'pins': pins}

if __name__ == '__main__':
    paper = Path(__file__).resolve().parents[1]/'paper'
    for name, draw in FIGURES.items():
        (paper/f'again-{name}.svg').write_text(draw())
