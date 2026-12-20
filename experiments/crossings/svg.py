"""One ordinary SVG cell per visit pair. Row i runs down, column j runs right."""
from html import escape
from . import UNKNOWN


def grid(sheet, x, y, width, height, ink="#006d67", blank="#eff2ec", missing="#bc6613"):
    """An SVG fragment for embedding in a larger figure."""
    m, n = len(sheet.a), len(sheet.b)
    parts = [f'<svg x="{x}" y="{y}" width="{width}" height="{height}" '
             f'viewBox="0 0 {n} {m}" preserveAspectRatio="none" shape-rendering="crispEdges">',
             f'<rect width="{n}" height="{m}" fill="{escape(blank)}"/>']
    for answer, color in ((True, ink), (UNKNOWN, missing)):
        cells = ''.join(f'M{j} {i}h1v1h-1z' for i, j in sheet.indices(answer))
        if cells:
            parts.append(f'<path fill="{escape(color)}" d="{cells}"/>')
    return '\n'.join(parts + ["</svg>"])


def document(width, height, title, content):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" role="img" width="{width}" '
            f'height="{height}" viewBox="0 0 {width} {height}">\n'
            f'<title>{escape(title)}</title>\n{content}\n</svg>\n')


def svg(sheet, cell=6, title="Agreement by visit", **colors):
    if cell <= 0:
        raise ValueError("cell size must be positive")
    w, h = cell * len(sheet.b), cell * len(sheet.a)
    title += (f". Rows downward, columns rightward. {sheet.count()} agree, "
              f"{sheet.count(False)} disagree, {sheet.count(UNKNOWN)} unknown.")
    return document(w, h, title, grid(sheet, 0, 0, w, h, **colors))
