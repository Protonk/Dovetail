"""Exact residual intersections in §§10–11. Run with --svg for the figure.

Only the drawing of the real locus uses floating point. The point labels,
displacement intervals and arithmetic checks come from the integer equation.
"""
from math import cos, isqrt, pi, sqrt
import sys


def value(x, y):
    return x**3 - x*x - 79*x + 289 - y*y - x*y


def chord(t):
    """Both integral residual points on y + 15 = t (x - 1), with multiplicity."""
    s = t*t + t - 2
    d = s*s - 4*(29*t - 63)
    if d < 0 or isqrt(d)**2 != d:
        raise ValueError("no integral residual pair")
    g = isqrt(d)
    pair = [(1 + u, t*u - 15) for u in ((s-g)//2, (s+g)//2)]
    assert all(value(x, y) == 0 for x, y in pair)
    return pair


def locus(x):
    return 4*x**3 - 3*x*x - 316*x + 1156


def edge(lo, hi):
    """Locate a turning point for plotting. Each bracket contains a sign change."""
    assert locus(lo)*locus(hi) < 0
    for _ in range(55):
        mid = (lo+hi)/2
        if locus(lo)*locus(mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def svg():
    ink, teal, rust, grid = "#192f45", "#006961", "#a3411d", "#b1c2ca"
    def X(x):
        return 34 + (x+12)*15
    def Y(y):
        return 263 - 0.91*y
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="860" height="488" '
             'viewBox="0 0 860 488" font-family="Libertinus Serif, Georgia, serif" font-size="22">',
             '<title>Two secants through −P. The residual x intervals are [4,38] and [−7,27].</title>',
             '<defs><clipPath id="plot"><rect x="34" y="53" width="794" height="368"/></clipPath></defs>']
    def line(x, y, u, v, colour, weight=1.4, extra=""):
        parts.append(f'<path d="M{x:.1f} {y:.1f} L{u:.1f} {v:.1f}" fill="none" '
                     f'stroke="{colour}" stroke-width="{weight}" {extra}/>')
    def label(x, y, text, colour=ink, size=22):
        parts.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" '
                     f'font-size="{size}" text-anchor="middle">{text}</text>')
    def dot(x, y, colour):
        parts.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="6" '
                     f'stroke="white" stroke-width="1.7" fill="{colour}"/>')
    line(34,Y(0),828,Y(0),grid)
    line(X(0),53,X(0),421,grid)
    label(842,Y(0)+6,"x")
    label(X(0),43,"y")
    for tick in (-100,100,200):
        line(X(0)-5,Y(tick),X(0)+5,Y(tick),grid)
        label(X(0)-32,Y(tick)+6,str(tick).replace("-","−"),ink,18)

    parts.append('<g clip-path="url(#plot)">')
    left, right, tail = edge(-11,-10), edge(5,5.5), edge(5.5,6)
    # Travel slowly near the vertical tangents. The oval is a separate path.
    oval = [left+(right-left)*(1-cos(pi*i/160))/2 for i in range(161)]
    unbounded = [tail+(42-tail)*(i/180)**2 for i in range(181)]
    for xs in (oval,unbounded):
        path = []
        for sign, points in [(1,xs[::-1]),(-1,xs)]:
            for x in points:
                y = (-x+sign*sqrt(max(locus(x),0)))/2
                path.append(f'{X(x):.1f} {Y(y):.1f}')
        parts.append(f'<path d="M{" L".join(path)}" fill="none" stroke="{ink}" stroke-width="2.8"/>')
    for t,colour in [(6,teal),(-5,rust)]:
        line(X(-12),Y(-15-13*t),X(42),Y(-15+41*t),colour,2.6)
    parts.append('</g>')
    for t,colour,bar,dy in [(6,teal,36,-10),(-5,rust,450,26)]:
        pair = chord(t)
        for x,y in pair:
            line(X(x),bar,X(x),Y(y),colour,1.4,'stroke-dasharray="5 5" opacity=".75"')
            line(X(x),bar-6,X(x),bar+6,colour,2)
            label(X(x),bar+dy,str(x).replace("-","−"),colour)
            dot(x,y,colour)
        a,b = (X(x) for x,_ in pair)
        line(a,bar,b,bar,colour,2)
        label((a+b)/2,bar+dy,"34",colour)
    dot(1,-15,ink)
    label(X(1)-29,Y(-15)+46,"−P")
    line(X(1)-17,Y(-15)+29,X(1)-4,Y(-15)+8,ink)
    label(X(21),Y(105)-20,"t = 6",teal)
    label(X(15),Y(-85)+40,"t = −5",rust)
    parts.append('</svg>')
    return "\n".join(parts)


if __name__ == "__main__":
    if sys.argv[1:] == ["--svg"]:
        print(svg())
    else:
        for slope in (6,-5,3):
            pair = chord(slope)
            print(slope, pair, "residues at 19", [(4*x-6)%19 for x,_ in pair])
