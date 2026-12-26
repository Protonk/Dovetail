"""Rebuild Which Prime Did You Use? diagrams. Only drawing locations are rounded."""
import argparse
from math import cos, pi, sin, sqrt
from pathlib import Path

import which_prime as game

PAPER = Path(__file__).resolve().parents[1] / "paper"
INK, SEA, RUST, GREY = "#173047", "#006966", "#aa4324", "#a5b6c0"
PINS = [game.point(t) for t in game.TWELVE]
ORDER = game.cyclic_order(game.TWELVE)


class Sheet:
    def __init__(self, height, title, desc):
        self.lines = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="800" height="{height}" '
            f'viewBox="0 0 800 {height}" role="img" aria-labelledby="title desc">',
            f'<title id="title">{title}</title><desc id="desc">{desc}</desc>',
            '<rect width="100%" height="100%" fill="white"/>',
            '<g font-family="Helvetica, Arial, sans-serif" text-anchor="middle">']

    def text(self, x, y, s, size=18, color=INK, weight="normal"):
        self.lines.append(f'<text x="{x:.2f}" y="{y:.2f}" fill="{color}" '
                          f'font-size="{size}" font-weight="{weight}">{s}</text>')

    def line(self, u, v, color=GREY, width=1.5, dotted=False):
        dash = ' stroke-dasharray="6 5"' if dotted else ''
        self.lines.append(f'<line x1="{u[0]:.2f}" y1="{u[1]:.2f}" '
                          f'x2="{v[0]:.2f}" y2="{v[1]:.2f}" '
                          f'stroke="{color}" stroke-width="{width}"{dash}/>')

    def circle(self, x, y, r, filled=False):
        fill = INK if filled else 'white'
        self.lines.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" '
                          f'stroke="{INK}" stroke-width="2" fill="{fill}"/>')

    def wheel(self, x, y, r, points, pairs=(), cuts=(), bit=None):
        def xy(u, v, offset=0):
            return x+(r+offset)*u, y-(r+offset)*v

        def place(i, offset=0):
            a,b,c = points[i]
            return xy(a/c,b/c,offset)

        self.circle(x,y,r)
        for i,j in sorted(pairs):
            self.line(place(i),place(j),SEA,2.3)
        for a,b,c in cuts:
            m = a*a+b*b
            h = sqrt(m-c*c)/m
            self.line(xy(-a*c/m+b*h,-b*c/m-a*h),xy(-a*c/m-b*h,-b*c/m+a*h),
                      RUST,2.5,True)
        for i in range(len(points)):
            self.circle(*place(i),5.5,bit is None or bit(i))
            u,v = place(i,21)
            self.text(u,v+6,i,19,INK,"bold")

    def svg(self):
        return "\n".join(self.lines+["</g>", "</svg>", ""])


def pair_sheet():
    s = Sheet(334, "The same pins at 7 and 11",
              "Each chord crosses the vertical line at 7 or the horizontal line at 11.")
    for x,p,cut in [(208,7,(1,0,0)),(592,11,(0,1,0))]:
        s.text(x,24,f"Modulo {p}",22,SEA,"bold")
        s.wheel(x,184,117,PINS,game.collisions(game.TWELVE,[p]),[cut])
    return s.svg()


def order_sheet():
    s = Sheet(158, "Two orders on the same twelve pins",
              "All twelve gaps change in number order. Eight change in angular order.")
    for order,y,name in [(list(range(12)),34,"Number"),(ORDER,100,"Angle")]:
        s.text(53,y+4,name,19,SEA,"bold")
        for j,i in enumerate(order):
            x = 130+56*j
            s.circle(x,y,9,i%2==0)
            s.text(x,y+32,i,18)
            if i%2!=order[(j+1)%12]%2:
                s.line((x+28,y-10),(x+28,y+10),RUST,3.5)
    return s.svg()


def cut_sheet():
    s = Sheet(316, "Checking the four lines",
              "The four factors are in product order. Filled pins have positive product.")
    cuts = [(1,-2,0),(1,-1,0),(3,-1,0),(1,1,-1)]
    s.wheel(161,158,121,PINS,cuts=cuts,bit=lambda i:i%2==0)
    for col,name in enumerate(["Pin","I","II","III","IV","Product"]):
        s.text(385+70*col,23,name,17,SEA,"bold")
    for i,t in enumerate(game.TWELVE):
        y = 49+23*i
        signs = [game.evaluate([line],t) for line in cuts]
        assert all(signs)
        signs.append(game.quartic(t))
        s.text(385,y,i,17)
        for j,v in enumerate(signs,1):
            s.text(385+70*j,y,'+' if v>0 else '−',19,SEA if j==5 else INK,"bold")
    s.line((356,31),(778,31))
    return s.svg()


def eight_sheet():
    s = Sheet(266,"Eight pins in one block",
              "Quadrant three goes from six to one. Parity changes in all eight gaps.")
    points = [None]*8
    for j,i in enumerate(sum(game.EIGHT, ())):
        a = (2*j+1)*pi/8
        points[i] = cos(a),sin(a),1
    for x,caption,j in [(131,"First prime",0),(400,"Second prime",1),(669,"One bit",2)]:
        s.text(x,23,caption,20,SEA,"bold")
        if j==2:
            s.wheel(x,146,83,points,bit=lambda i:i%2==0)
        else:
            s.wheel(x,146,83,points,[(i,(i+1)%8) for i in range(j,8,2)],
                    [(1-j,j,0)])
    return s.svg()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for name,draw in [("pairs",pair_sheet),("orders",order_sheet),
                      ("cuts",cut_sheet),("eight",eight_sheet)]:
        path = PAPER / f"prime-{name}.svg"
        if args.check:
            if path.read_text() != draw():
                raise SystemExit(f"Illustration changed at {path}")
        else:
            path.write_text(draw())
