"""Generate the two diagrams. Only the curves for display use binary64."""
from math import fsum, pi, sin
from pathlib import Path

from cut_prices import ledger, peaks
from other_end_figures import INK, RUST, TEAL, GRID, header, path, text


def jump_value(n, u, averaged):
    return .5+2/pi*fsum((1-j/n if averaged else 1)*sin(j*u)/j for j in range(1, n, 2))


def jump():
    svg = header(720, 188, 'First crest at two cutoffs',
                 'Horizontal units are pi over 32. The first crest moves from two to one. '
                 'The dashed averages stay between zero and one.')
    svg.append('<rect width="720" height="188" fill="white"/>')
    for offset, n in ((0, 16), (360, 32)):
        origin = offset+190
        svg.append(text(offset+38, 18, f'n = {n}', 'start', size=17))
        for tick, y in ((0, 148), (1, 42)):
            svg.append(path([(origin-152, y), (origin+152, y)], GRID, 1))
            svg.append(text(origin-164, y+5, tick, 'end', size=15))
        for tick in (-4, -2, 0, 2, 4):
            x = origin+38*tick
            svg.append(text(x, 182, str(tick).replace('-', '−'), size=16))
        svg.append(path([(origin, 25), (origin, 161)], GRID, 1))
        for average, colour in ((False, RUST), (True, TEAL)):
            points = [(origin+38*i/36, 148-106*jump_value(n, i*pi/(32*36), average))
                      for i in range(-144, 145)]
            svg.append(path(points, colour, 2.6, average))
        xp = origin+38*32/n
        yp = 148-106*jump_value(n, pi/n, False)
        svg.append(path([(xp, yp), (xp, 161)], RUST, 1, True))
        svg.append(f'<circle cx="{xp:g}" cy="{yp:g}" r="4.6" fill="{RUST}"/>')
        svg.append(text(xp, 19, int(32/n), color=RUST, size=16))
    return '\n'.join(svg+['</g>', '</svg>', ''])


def charges():
    svg = header(720, 192, 'Price and charge for half-degree 64',
                 'The first seventeen central intervals. Each panel divides magnitudes '
                 'by its own maximum over all cuts. The peaks are at zero and four.')
    svg.append('<rect width="720" height="192" fill="white"/>')
    rates, terms, _ = ledger(64)
    for base, label, row, colour in [(35, 'Unit price', rates, TEAL),
                                     (395, 'Actual charge', terms, RUST)]:
        top, = peaks(row)
        high = abs(row[top])
        svg.append(text(base, 19, label, 'start', size=18))
        svg.append(text(base+307, 19, f'peak at {top}', 'end', color=colour, size=16))
        for tick, y in [('1', 42), ('½', 99), ('0', 156)]:
            svg.append(path([(base-6, y), (base+315, y)], GRID, 1))
            svg.append(text(base-14, y+5, tick, 'end', size=15))
        for j in range(17):
            x = base+19*j
            y = 156-114*float(abs(row[j])/high)
            svg.append(path([(x, 156), (x, y)], colour, 5 if j == top else 2))
            dot = 5 if j == top else 3.25
            svg.append(f'<circle cx="{x}" cy="{y:g}" r="{dot}" fill="{colour}"/>')
            if j % 4 == 0:
                svg.append(text(x, 181, j, color=INK, size=16))
    return '\n'.join(svg+['</g>', '</svg>', ''])


if __name__ == '__main__':
    paper = Path(__file__).resolve().parents[1]/'paper'
    (paper/'cut-crest.svg').write_text(jump())
    (paper/'cut-charge.svg').write_text(charges())
