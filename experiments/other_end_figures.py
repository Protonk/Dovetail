"""Draw either the unit impulses or the two independent integrations on 389a1."""
import argparse
from math import exp, fsum, pi, sqrt

from small import coefficients
from other_end import PULSE

INK, TEAL, RUST, GRID = "#192f44", "#006a65", "#973c20", "#b3c3cb"


def traces(positions, steps=400, terms=128, limit=6):
    """Plotting only. Simpson on each side, binary64. No known zero is inserted."""
    sign, a = coefficients(389, 1, -2, terms)
    assert sign == 1
    c = 2*pi/sqrt(389)
    mid = limit*steps
    if mid % 2:
        raise ValueError("need pairs of panels")

    def sample(i):
        t = c*exp(abs(i-mid)/steps)
        q = exp(-t)
        total = 0.
        for weight in reversed(a[1:]):
            total = q*(weight+total)
        return t*total

    signal = [sample(i) for i in range(2*mid+1)]

    def side(start, stop, j, direction):
        totals = [0.]*4
        for i in range(start, stop+1):
            weight = 1 if i in (start, stop) else 4 if i % 2 else 2
            u = (j-i)/steps
            w = weight*signal[i]
            totals[0] += w
            totals[1] += w*u
            totals[2] += w*u*u/2
            totals[3] += w*u*u*u/6
        return tuple(direction*z/(3*steps) for z in totals)

    for x in positions:
        j = mid + round(x*steps)
        if j % 2 or not 0 < j < 2*mid or (j-mid)/steps != x:
            raise ValueError("position must be an interior endpoint of a panel pair")
        yield x, side(0, j, j, 1), side(j, 2*mid, j, -1)


def header(w, h, title, desc):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">',
            f'<title id="title">{title}</title><desc id="desc">{desc}</desc>',
            f'<g fill="{INK}" font-family="Helvetica, Arial, sans-serif" font-size="18">']


def text(x, y, label, anchor="middle", color=INK, size=18):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" '
            f'font-size="{size}">{label}</text>')


def path(points, color=INK, width=1.5, dashed=False):
    coords = " ".join(f"{x:g},{y:g}" for x, y in points)
    dash = ' stroke-dasharray="9 6"' if dashed else ""
    return f'<polyline points="{coords}" fill="none" stroke="{color}" stroke-width="{width}"{dash}/>'


def tent():
    nodes = header(900, 268, "Three impulses, two running totals",
                   "A positive unit at each end and minus two at zero give two opposite "
                   "steps and then a tent of area one.")
    for i, title in enumerate(("Input", "Pass 1", "Pass 2")):
        x = 150 + 300*i
        nodes.append(text(x, 25, title, size=22))
        nodes.append(path([(x-132, 121), (x+132, 121)]))
        for j in (-1, 0, 1):
            v = x+83*j
            nodes.append(path([(v, 47), (v, 223)], GRID, 1))
            nodes.append(text(v, 251, str(j).replace("-", "−")))
        if i == 0:
            for j, mass in PULSE:
                v, h = x+83*j, 121-41*mass
                color = TEAL if mass>0 else RUST
                nodes.append(path([(v, 121), (v, h)], color, 4))
                nodes.append(f'<circle cx="{v}" cy="{h}" r="6" fill="{color}"/>')
                nodes.append(text(v+9, h+21 if mass<0 else h-13, "+1" if mass>0 else "−2",
                                  "start", color, 20))
        elif i == 1:
            for l, r, h in [(-132,-83,121),(-83,0,64),(0,83,178),(83,132,121)]:
                color = RUST if h > 121 else TEAL
                nodes.append(path([(x+l,h),(x+r,h)], color, 4))
                for v, fill in [(l, color),(r, "white")]:
                    if abs(v) != 132:
                        nodes.append(f'<circle cx="{x+v}" cy="{h}" r="4.5" '
                                     f'fill="{fill}" stroke="{color}" stroke-width="2"/>')
            nodes.append(text(x-42, 53, "+1", color=TEAL))
            nodes.append(text(x+42, 201, "−1", color=RUST))
        else:
            nodes.append(f'<polygon points="{x-83},121 {x},64 {x+83},121" fill="#deefeb"/>')
            nodes.append(path([(x-132,121),(x-83,121),(x,64),(x+83,121),(x+132,121)], TEAL, 4))
            nodes.append(text(x+15, 62, "1", "start", TEAL))
            nodes.append(text(x, 174, "Area 1"))
    return "\n".join(nodes+["</g></svg>"])


def both_ends():
    nodes = header(940, 548, "Four passes on 389a1",
                   "The first two pairs coincide. On pass three the vertical separation "
                   "is constant. On pass four the two traces meet only at zero.")
    data = list(traces([j/50 for j in range(-100, 101)]))
    for i, (label, color) in enumerate([("From the left", TEAL), ("From the right", RUST)]):
        x = 245 + 247*i
        nodes.append(path([(x,19),(x+53,19)], color, 3.5, bool(i)))
        nodes.append(text(x+65, 26, label, "start", color, 21))
    for k, ticks in enumerate(((-.2,0,.2),(0,.15,.3),(-.8,0,.8),(0,.8,1.6))):
        l, top = 60+466*(k%2), 92+250*(k//2)
        dx, dy = 390, 155

        def xy(x, y):
            return (round(l+dx*(x+2)/4, 2), round(top+dy*(ticks[-1]-y)/(ticks[-1]-ticks[0]), 2))

        nodes.append(text(l+dx/2,top-26,f"Pass {k+1}", size=22))
        for t in ticks:
            y = xy(0, t)[1]
            nodes.append(path([(l,y),(l+dx,y)], INK if t==0 else GRID, 1))
            nodes.append(text(l-9, y+6, str(t).replace("-", "−"), "end"))
        for v in (-2,-1,0,1,2):
            x = xy(v, 0)[0]
            nodes.append(path([(x,top),(x,top+dy)], GRID, 1))
            nodes.append(text(x, top+dy+29, str(v).replace("-", "−")))
        for side, color in enumerate((TEAL, RUST)):
            points = [xy(row[0], row[1+side][k]) for row in data]
            nodes.append(path(points, color, 4 if side==0 else 3.5, bool(side)))
    return "\n".join(nodes+["</g></svg>"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing", choices=["tent", "both-ends", "readings"])
    drawing = parser.parse_args().drawing
    if drawing == "readings":
        for x, left, right in traces([-2, -1, 0, 1, 2]):
            for k, (a, b) in enumerate(zip(left, right), 1):
                print(f"{k}  {x:2d}  {a: .12f}  {b: .12f}  {fsum([a, -b]): .12f}")
    else:
        print(tent() if drawing == "tent" else both_ends())
