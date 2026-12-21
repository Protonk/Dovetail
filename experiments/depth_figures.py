"""Make the two drawings from the instructions printed in How Deep?"""
import argparse

from itertools import product
from two_squares import STRAIGHT, TURNED, move, square, trace

INK, BLUE, RED = "#1b3145", "#006b69", "#9e411d"


def disk(pair, radius):
    """Positions in the disk on the full grid or a sheet of side five."""
    if pair not in (None, STRAIGHT, TURNED):
        raise ValueError("expected the full grid or one of the two squares")
    bound = radius if pair is None else radius//5
    return {p for v in product(range(-bound, bound+1), repeat=2)
            for p in (v if pair is None else move(pair, v),) if square(p) <= radius**2}


def counts():
    rows = ['<svg xmlns="http://www.w3.org/2000/svg" width="720" height="210" '
            'viewBox="0 0 720 210" role="img"><title>All positions of length at most '
            'five and the two sets of possible stops.</title>',
            '<rect width="100%" height="100%" fill="white"/>']
    for cx, title, pair, ink in ((120, "All dots", None, INK),
                                  (360, "First sheet", STRAIGHT, BLUE),
                                  (600, "Second sheet", TURNED, RED)):
        rows.append(f'<circle cx="{cx}" cy="91" r="80" stroke="{ink}" fill="none"/>')
        pts = disk(pair, 5)
        for x, y in sorted(disk(None, 5)):
            r, fill = (5, ink) if (x, y) in pts else (2, "#b6c3cd")
            rows.append(f'<circle cx="{cx+16*x}" cy="{91-16*y}" r="{r}" fill="{fill}"/>')
        rows.append(f'<text x="{cx}" y="202" text-anchor="middle" font-size="19" '
                    f'font-family="DejaVu Sans, sans-serif" fill="{ink}">{title}</text>')
    return "\n".join(rows+["</svg>"])+"\n"


def picture(name):
    if name == "five-steps":
        return counts()
    strip = name == "seven-lines"
    width, height = (720, 205) if strip else (720, 276)
    desc = ("The walk b A b A b A b reaches the east line at 25, staying within three rows."
            if strip else "Two squares with the same side length. One follows the grid, "
            "the other has arrows (3,4) and (−4,3).")
    rows = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img"><title>{desc}</title>',
            '<rect width="100%" height="100%" fill="white"/>',
            '<g font-family="DejaVu Sans, sans-serif" font-size="17" fill="'+INK+'">']

    def line(p, q, color, weight=1, extra=""):
        rows.append(f'<line x1="{p[0]}" y1="{p[1]}" x2="{q[0]}" y2="{q[1]}" '
                    f'stroke="{color}" stroke-width="{weight}" {extra}/>')

    def label(x, y, s, color=INK):
        rows.append(f'<text x="{x}" y="{y}" text-anchor="middle" fill="{color}" '
                    f'stroke="white" stroke-width="4" paint-order="stroke">{s}</text>')

    def dot(p, color):
        rows.append(f'<circle cx="{p[0]}" cy="{p[1]}" r="4.4" fill="{color}"/>')

    def panel(ox, oy, step, bounds, pair):
        def at(a, b):
            return ox+step*a, oy-step*b
        x0, x1, y0, y1 = bounds
        for i in range(x0, x1+1):
            line(at(i, y0), at(i, y1), "#c5d0d4")
        for j in range(y0, y1+1):
            line(at(x0, j), at(x1, j), "#c5d0d4" if j else INK, 1 if j else 1.6)
        if strip:
            word = "bAbAbAb"
            path = trace(pair, word)
            for p, w, q in path.edges():
                a, b = at(*p), at(*q)
                color = BLUE if w == "A" else RED
                line(a, b, color, 3.5)
                label((a[0]+b[0])//2, (a[1]+b[1])//2+5, w, color)
                dot(b, INK)
            dot(at(0, 0), INK)
            for i in range(0, 26, 5):
                label(*at(i, -4), str(i))
            for y in (3, -3):
                label(ox-28, at(0, y)[1]+6, str(y))
        else:
            path = trace(pair, "ABab")
            coords = [at(*p) for p in path.states]
            rows.append('<polygon points="'+' '.join(f'{x},{y}' for x, y in coords)+
                        '" fill="#007474" fill-opacity=".07"/>')
            for i in (1, 2):
                line(coords[i], coords[i+1], INK, 1.6, 'stroke-dasharray="5,4"')
            for (a, b), w, color in zip(pair, "AB", (BLUE, RED)):
                x, y = at(a, b)
                line((ox, oy), (x, y), color, 3.5)
                # Both arrows have length five grid units.
                tips = [(x, y)] + [(x-3*a+i*b, y+3*b+i*a) for i in (-1, 1)]
                rows.append('<polygon points="'+' '.join(f'{u},{v}' for u,v in tips)+
                            f'" fill="{color}"/>')
                label(x+(16 if a > 0 else -14), y-6, w, color)
            dot((ox, oy), INK)
            label(ox-14, oy+19, "O")

    if strip:
        panel(60, 88, 25, (0, 25, -3, 3), TURNED)
    else:
        for x, pair in zip((150, 522), (STRAIGHT, TURNED)):
            panel(x, 222, 25, (-5, 7, -2, 8), pair)
    return "\n".join(rows+['</g></svg>']) + "\n"


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("name", choices=("two-squares", "seven-lines", "five-steps"))
    print(picture(cli.parse_args().name), end="")
