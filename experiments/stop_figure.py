"""Strip placements and the two sets of possible readings."""
from pathlib import Path
from near_figures import canvas, dot, finish
from other_end_figures import path, text, GRID, INK, TEAL, RUST


def draw():
    svg = canvas(127, 'A strip of length two between consecutive marks',
                 'A gap of three allows a miss. In a gap of two, including '
                 'the left endpoint gives a hit and excluding it gives a miss.')
    for j, (gap, closed, result) in enumerate(((3, True, 'Miss'), (2, True, 'Hit'),
                                              (2, False, 'Miss'))):
        x = 120+240*j
        hue = TEAL if result == 'Hit' else RUST
        svg.append(text(x, 21, f'Gap of {gap}'))
        svg.append(path([(x-102, 62), (x+102, 62)], INK, 1))
        for s in (-1, 1):
            pos = x+s*30*gap
            svg.append(path([(pos, 39), (pos, 85)], INK, 2.5))
        svg.append(path([(x-60, 62), (x+60, 62)], hue, 4))
        for s in (-1, 1):
            svg.append(dot(x+s*60, 62, 8, hue))
            if s > 0 or not closed:
                svg.append(dot(x+s*60, 62, 5, 'white'))
        svg.append(text(x, 114, result, color=hue))
    return finish(svg)


def limits():
    svg = canvas(161, 'Compatible limits and next estimates',
                 'At stage two the smallest possible next estimate is negative. '
                 'At stage three it is strictly positive. Units are sixteenths.')
    x = lambda t: 293+35*t
    for k in (0, 4, 8):
        svg.append(path([(x(k), 24), (x(k), 155)], INK if k == 0 else GRID, 1))
        svg.append(text(x(k), 16, k, size=16))
    for i, (lo, hi, radius) in enumerate(((1, 9, 2), (2, 6, 1))):
        y = 43+i*70
        svg.append(text(6, y+19, f'Stage {i+2}', 'start'))
        for label, a, b, row, hue in (('Limit', lo, hi, y, TEAL),
                                      ('Next estimate', lo-radius, hi+radius, y+28, RUST)):
            svg.append(text(206, row+6, label, 'end', size=16))
            svg.append(path([(x(a), row), (x(b), row)], hue, 3))
            for t, step in ((a, -20), (b, 20)):
                svg.append(dot(x(t), row, 5, hue))
                svg.append(text(x(t)+step, row+6, str(t).replace('-', '−'), color=hue, size=16))
    return finish(svg)


if __name__ == '__main__':
    paper = Path(__file__).resolve().parents[1]/'paper'
    (paper/'stop-strip.svg').write_text(draw())
    (paper/'stop-limits.svg').write_text(limits())
