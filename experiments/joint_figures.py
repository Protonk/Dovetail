"""The two drawings for Which Ten? §13. Print one SVG to stdout."""
import argparse

import joint_moves as game
from old_reviews import bit

INK = "#192f44"
TEAL = "#006a65"
RUST = "#973c20"


def header(w, h, title, description):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">',
            f'<title id="title">{title}</title>', f'<desc id="desc">{description}</desc>',
            f'<g fill="{INK}" font-family="Helvetica, Arial, sans-serif" '
            'text-anchor="middle" font-size="19">']


def label(x, y, value, color=INK, size=19):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}">{value}</text>'


def squares():
    svg = header(800, 244, "Eight squares in two groups",
                 "Each small square contains two filled departure corners and two open "
                 "corners. Dashed links add 1 across, 8 down. No link changes the bit at 13.")
    for i, group in enumerate(game.components()):
        x0 = 88 + i * 400
        color = (TEAL, RUST)[i]
        svg.append(label(x0+112, 22, f"Bit {bit(13, group[0])} at 13", color, 21))
        for j in range(2):
            x, y = x0+224*j, 74+126*j
            svg.extend([
                f'<path d="M{x0+34} {y}h55 m46 0h55 M{x} 108v13 m0 32v13" '
                f'fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="6 4"/>',
                label(x0+112, y+6, "+1"), label(x, 143, "+8")])
        for w in group:
            x, y = x0 + 224*(w & 1), 74 + 126*(w >> 3)
            svg.append(f'<rect x="{x-29}" y="{y-29}" width="58" height="58" '
                       f'fill="white" stroke="{color}" stroke-width="3"/>')
            for a, b in ((-29,-29), (29,-29), (29,29), (-29,29)):
                fill = color if a == b else "white"
                svg.append(f'<circle cx="{x+a}" cy="{y+b}" r="6" stroke="{color}" '
                           f'stroke-width="2.5" fill="{fill}"/>')
            svg.append(label(x, y+8, w, color, 24))
    return "\n".join(svg + ["</g></svg>", ""])


def board():
    svg = header(800, 323, "Which return gives 0000?",
                 "Rows give the reference at 47, columns that at 233. R fills the "
                 "two diagonal blocks, T the other two. Adding 2 to a label changes nothing.")
    labels = [w for group in game.components() for w in group]
    rows, cols = [sorted(labels, key=lambda w: (bit(p, w), w)) for p in (47, 233)]
    svg.extend([label(447, 21, "233"), label(51, 184, "47")])
    for i in range(8):
        x, y = 160+82*i, 72+32*i
        svg.extend([label(x, 48, cols[i]), label(96, y+7, rows[i])])
        for j, v in enumerate(cols):
            verdict = game.verdicts(game.publications([(rows[i], v)]))[(), (0,0,0,0)]
            assert verdict in ("R", "T")
            color, tint = (TEAL, "#dcf0eb") if verdict == "R" else (RUST, "#f9e7dd")
            center = 160+82*j
            svg.append(f'<rect x="{center-40}" y="{y-15}" height="30" width="80" '
                       f'fill="{tint}"/>')
            svg.append(label(center, y+7, verdict, color, 20))
    svg.append(f'<path d="M447 29v283 M79 184h696" stroke="{INK}" stroke-width="2"/>')
    return "\n".join(svg + ["</g></svg>", ""])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("figure", choices=("squares", "board"))
    args = parser.parse_args()
    print((squares if args.figure == "squares" else board)(), end="")
