"""Run from any directory. With no arguments, print the three experiments.

--write regenerates the figures and the offline experiment.
--pair K I J inspects an individual cell in the first experiment.
"""
import argparse
from html import escape
from pathlib import Path
from crossings import after, cross
from crossings.svg import document, grid
from stein_walks import ask, inventory, joint, read, readers, two_walks, words

OUT = Path(__file__).resolve().parents[1] / 'teaching'
INK, FAINT, SEA, PLUM, RED = '#152f3c', '#4e6570', '#006d67', '#624595', '#b3411e'


def label(x, y, message, size=17, fill=INK, weight=400, anchor='start'):
    return (f'<text x="{x}" y="{y}" fill="{fill}" text-anchor="{anchor}" '
            f'font-family="Helvetica,Arial,sans-serif" font-weight="{weight}" '
            f'font-size="{size}">{escape(str(message))}</text>')


def figure(width, height, title, subtitle, layers):
    head = [f'<rect width="{width}" height="{height}" fill="#fffdf7"/>',
            label(28, 39, title, 26, weight=700), label(28, 68, subtitle, 17, FAINT)]
    return document(width, height, title + '. ' + subtitle, '\n'.join(head + layers))


def walks_picture():
    layers = []
    for col, name in enumerate(('At 13', 'At 19', 'Both')):
        x = 109 + 230*col
        ink = (SEA, PLUM, RED)[col]
        layers.append(label(x, 110, name, 18, ink, 700))
        for k in range(3):
            y = 125 + 251*k
            if col == 0:
                layers.append(label(28, y+109, f'k = {k}', 18, weight=700))
            sheet = two_walks(k)[col]
            layers.extend([grid(sheet, x, y, 210, 210, ink),
                           label(x+105, y+232, sheet.count(), 17, ink, 700, 'middle')])
    return figure(806, 883, 'Where do the two walks agree?',
                  'Read i down and j across from 0 to 69. A mark in both left grids earns a mark on the right.',
                  layers)


def words_picture():
    layers = []
    for x, path, word, ink in zip((28, 384), words(), ('D⁷⁰ A B D⁷⁰', 'D⁷⁰ A D⁷⁰ B'), (SEA, PLUM)):
        s = cross(path, path, joint)
        count = len(set(map(joint, path)))
        layers.extend([label(x, 113, word, 20, ink, 700), grid(s, x, 132, 330, 330, ink),
                       label(x, 493, f'{count} distinct pairs of reductions', 18, ink, 700)])
    return figure(742, 520, 'Which visits repeat a joint state?',
                  'Each walk against itself, from 0 to 142. Off the diagonal, a mark means a return.',
                  layers)


def classes(state):
    names = {0: '0', 6: 'V', 11: 'U', 13: 'U + V'}
    labels = (names.get(c, f'{c:04b}'[::-1]) for c in state)
    return 'all 16' if len(state) == 16 else '{' + ', '.join(labels) + '}'


def visits():
    """All branches are computed here. The browser only opens selections."""
    same, _ = readers()
    panels = []
    for i, j in same.indices():
        x, y = same.pair(i, j)
        columns = ''.join(f'<div>Asked {", ".join(map(str, path.moves[:t])) or "nothing"}'
                          f'<strong>{classes(state)}</strong></div>'
                          for path, t, state in ((same.a, i, x), (same.b, j, y)))
        choices = []
        for p in (5, 13, 17, 19):
            trial = after([p], ask, lambda state: state)
            u, v = trial(x), trial(y)
            outcome = 'Still equal' if len(u) == len(v) else 'Different counts'
            choices.append(f'<details><summary>Ask at {p}</summary><div class="pair">'
                           f'<strong>{classes(u)} · {len(u)}</strong>'
                           f'<strong>{classes(v)} · {len(v)}</strong></div>'
                           f'<p>{outcome}</p></details>')
        panels.append(f'<details class="visit"><summary>Visit ({i}, {j}) · {len(x)} each</summary>'
                      f'<div class="pair">{columns}</div>{"".join(choices)}</details>')
    return (Path(__file__).with_name('visits.html.in').read_text()
            .replace('<!-- SHEET -->', same.svg(cell=34, title="Equal counts"))
            .replace('<!-- VISITS -->', '\n'.join(panels)))


def figures():
    return {'two-walks.svg': walks_picture(), 'words.svg': words_picture(), 'visits.html': visits()}


def report():
    for k in range(3):
        print('k =', k, '   13, 19, both', *(s.count() for s in two_walks(k)))
    a, b = words()
    print('Same endpoint', a[-1] == b[-1])
    for p in (13, 19):
        print('Same triples at', p, inventory(a, read(p)) == inventory(b, read(p)))
    print('Distinct joint states', *(len(set(map(joint, path))) for path in (a, b)))
    same, again = readers()
    for path in (same.a, same.b):
        print(path.moves, '  sizes', *map(len, path))
    for i, j in (same - again).indices():
        x, y = same.pair(i, j)
        print((i, j), classes(x), classes(y), '  ask at 5', len(ask(x, 5)), len(ask(y, 5)))


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('--write', action='store_true')
    args.add_argument('--pair', type=int, nargs=3, metavar=('K', 'I', 'J'))
    opts = args.parse_args()
    if opts.pair:
        k, i, j = opts.pair
        if k not in range(3) or i not in range(70) or j not in range(70):
            args.error('k must be 0, 1 or 2 and indices must lie in [0, 69]')
        a, b, both = two_walks(k)
        for v in both.pair(i, j):
            print(v, '  at 13, 19', *('O' if pt is None else pt for pt in joint(v)))
        print('Agree at 13, 19, both', a[i, j], b[i, j], both[i, j])
        return
    report()
    if opts.write:
        OUT.mkdir(exist_ok=True)
        for name, content in figures().items():
            (OUT / name).write_text(content, encoding='utf-8')


if __name__ == '__main__':
    main()
