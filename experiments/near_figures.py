"""The winning indices and stops use exact arithmetic. Floats place the ink."""
from fractions import Fraction as F
from math import pi, sqrt
from pathlib import Path

from cut_figures import jump_value
from near import charges, peaks, row
from near_packet import mask, modes, pair, radii, scale, times, value
from other_end_figures import header, path, text, TEAL, RUST, GRID, INK


def canvas(h, title, description):
    return header(720, h, title, description) + [
        f'<rect width="720" height="{h}" fill="white"/>']


def dot(x, y, r, color):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{color}"/>'


def finish(svg):
    return '\n'.join(svg + ['</g>', '</svg>', ''])


def difference():
    sites = radii(2)
    h = mask(sites[1:], 0)
    d = times(h, scale(F(1, 61), (61, -1332, 2400, -1088)))
    svg = canvas(213, 'What the clerk left out',
                 'The degree fourteen difference vanishes at the four given radii. '
                 'Its first nonzero Chebyshev coefficient is at six.')
    for x0, title, tick in ((52, 'Difference D at radius t', '0.1'),
                             (428, 'Coefficient of D at k', '0.05')):
        svg.append(text(x0, 19, title, 'start', size=17))
        for y0, label in ((50, tick), (112, '0'), (174, '−'+tick)):
            svg.append(path([(x0-4, y0), (x0+280, y0)], GRID, 1))
            svg.append(text(x0-9, y0+5, label, 'end', size=14))
    x = lambda t: 52+280*float(t)
    y = lambda t: 112-620*float(value(d, t*t))
    svg.append(path([(x(t), y(t)) for t in (F(i, 400) for i in range(401))], TEAL, 2.1))
    for t, label in zip(sites, ('0', '½', '¾', '1')):
        svg.append(dot(x(t), y(t), 4.5, RUST))
        svg.append(text(x(t), 202, label, size=16))
    for i, a in enumerate(modes(d)):
        u, v = 428+40*i, 112-1240*float(a)
        color = RUST if i == 3 else TEAL
        svg.append(path([(u, 112), (u, v)], color, 3))
        svg.append(dot(u, v, 5 if i == 3 else 3.5, color))
        svg.append(text(u, 202, 2*i, size=16))
    return finish(svg)


def crest():
    svg = canvas(158, 'Two readings of the same crest',
                 'The first maximum of the eight-mode sum falls on mark one '
                 'of the coarse scale and mark eight of the fine scale.')
    for offset, count in ((0, 8), (360, 64)):
        x0 = offset+44
        x = lambda u: x0+560*u
        y = lambda u: 123-74*jump_value(8, pi*u, False)
        svg.append(text(x0, 18, f'N = {count}', 'start', size=17))
        svg.append(text(x0+280, 18, f'crest at mark {count//8}', 'end', RUST, 16))
        for z in (0, 1):
            svg.append(path([(x0, 123-74*z), (x(.5), 123-74*z)], GRID, 1))
            svg.append(text(x0-12, 128-74*z, z, 'end', size=14))
        svg.append(path([(x(.125), y(.125)), (x(.125), 123)], RUST, 1.4, True))
        svg.append(path([(x(i/512), y(i/512)) for i in range(257)], TEAL, 2.2))
        for i in range(count//2+1):
            u = i/count
            svg.append(path([(x(u), 120), (x(u), 126)], INK, 1.2))
            svg.append(dot(x(u), y(u), 3.2 if count == 8 else 2.6, TEAL))
        svg.append(dot(x(.125), y(.125), 5, RUST))
        for i in range(5):
            svg.append(text(x(i/8), 146, i*(count//8), size=16))
    return finish(svg)


def retreat():
    f = pair(2, 5, F(1, 32))[0]
    svg = canvas(198, 'Two exact predictions with different largest charges',
                 'The peak of F moves from index thirteen at degree 126 '
                 'to three at degree 128. Each panel is scaled separately.')
    for offset, m in ((0, 63), (360, 64)):
        amounts = charges(row(m)[0], radii(m), lambda x: value(f, x*x))
        top, = peaks(amounts)
        high = abs(amounts[top])
        x0 = offset+40
        svg.append(text(x0, 20, f'Degree {2*m}', 'start', size=18))
        svg.append(text(x0+296, 20, f'peak at {top}', 'end', RUST, 17))
        for y, label in ((43, '1'), (101, '½'), (159, '0')):
            svg.append(path([(x0-7, y), (x0+306, y)], GRID, 1))
            svg.append(text(x0-14, y+5, label, 'end', size=15))
        for j in range(21):
            x = x0+15*j
            y = 159-116*float(abs(amounts[j])/high)
            color = RUST if j == top else TEAL
            svg.append(path([(x, 159), (x, y)], color, 4 if j == top else 2))
            svg.append(dot(x, y, 5 if j == top else 3.1, color))
            if j % 5 == 0:
                svg.append(text(x, 184, j, size=16))
    return finish(svg)


def stops():
    svg = canvas(205, 'First sixteen of the sixty-four strips',
                 'The first stop is four strips up. The second is sixteen strips up. '
                 'The inset radius alternates between six and three times the square root of two.')
    # The horizontal coordinate is height and the vertical coordinate is radius.
    x0, dx = 48, 39
    x = lambda i: x0+dx*i
    y = lambda r: 72+32*(6-r)
    for r, label in ((6, '6'), (3*sqrt(2), '3√2')):
        svg.append(path([(x0-5, y(r)), (x(16)+5, y(r))], GRID, 1))
        svg.append(text(x0-12, y(r)+4, label, 'end', size=14))
    for k, title, anchor in ((0, 'Departure', 'start'), (4, 'First stop', 'middle'),
                             (16, 'Second stop', 'end')):
        svg.append(text(x(k), 19, title, anchor, RUST, 17))
        svg.append(text(x(k), 41, f'strip {k}', anchor, INK, 15))
        svg.append(path([(x(k), 48), (x(k), 66)], RUST, 1.5))
    vertices = [(x(i), y(6 if i % 2 == 0 else 3*sqrt(2))) for i in range(17)]
    svg.append(path(vertices, TEAL, 2.4))
    for i, (a, b) in enumerate(vertices):
        svg.append(dot(a, b, 5 if i in (0, 4, 16) else 3,
                       RUST if i in (0, 4, 16) else TEAL))
    svg.append(path([(x0, 148), (x(16), 148)], GRID, 1.5))
    for i, label in ((0, '0'), (4, '½'), (8, '1'), (12, '1½'), (16, '2')):
        svg.append(path([(x(i), 144), (x(i), 152)], INK))
        svg.append(text(x(i), 172, label, size=16))
    svg.append(text(360, 197, 'Height above the bottom ring', size=16))
    return finish(svg)


if __name__ == '__main__':
    paper = Path(__file__).resolve().parents[1]/'paper'
    for draw in (difference, crest, retreat, stops):
        (paper/f'near-{draw.__name__}.svg').write_text(draw())
