"""Render the six questions in teaching/third.md. No arithmetic in the renderer."""
from crossings import UNKNOWN
from crossings.svg import grid
from sheets import FAINT, INK, OUT, PLUM, SEA, figure, label
from third_direction import PRIMES, sheets

DEST = OUT / "third.svg"
AMBER, NO = "#bb591d", "#e2e7e7"


def picture():
    rational, finite, rounded = sheets()
    extra = sheets(PRIMES + (31,))[1]
    early = sheets(stage=3)[2]
    odd = sheets(odd=3)[2]
    layers = []
    for i,(color,name) in enumerate(((SEA,"Same class"),(PLUM,"Rounds to zero"),
                                    (NO,"No"),(AMBER,"Undecided"))):
        x = (30,210,423,515)[i]
        layers += [f'<rect x="{x}" y="90" width="16" height="16" rx="2" fill="{color}"/>',
                   label(x+24,104,name,16)]
    layers.append(label(879,104,"n down   ·   k across",16,FAINT,anchor="end"))
    panels = ((rational,"Over the rationals"),(finite,"At the six primes"),
              (extra,"Add 31 to the six"),(early,"After 3 doublings"),
              (rounded,"After 6 doublings"),(odd,"Triple the offset"))
    for i,(sheet,title) in enumerate(panels):
        col,row = i%3,i//3
        x,y = 54+295*col,196+350*row
        color = SEA if row == 0 else PLUM
        layers += [label(x,y-47,title,20,INK,700),grid(sheet,x,y,225,225,color,NO,AMBER)]
        for j in range(9):
            layers += [label(x+12.5+25*j,y-10,j+1,15,FAINT,anchor="middle"),
                       label(x-12,y+18+25*j,j,15,FAINT,anchor="end")]
        for j in range(1,9):
            layers.append(f'<path d="M{x+25*j} {y}v225 M{x} {y+25*j}h225" '
                          'stroke="#fffdf7" opacity=".8"/>')
        counts = f"{sheet.count()} yes   ·   {sheet.count(False)} no"
        if sheet.count(UNKNOWN):
            counts += f"   ·   {sheet.count(UNKNOWN)} open"
        layers.append(label(x,y+249,counts,16,color,600))
    layers.append('<path d="M28 470H882" stroke="#cad4d4"/>')
    layers.append(label(54,841,"Bottom row uses scale 2^(k−1). The final panel keeps six doublings.",17,FAINT))
    return figure(910,868,"Can we still see the third direction?",
                  "Each step down doubles the offset. Each step right doubles the modulus or the scale.",
                  layers)


if __name__ == "__main__":
    DEST.write_text(picture())
