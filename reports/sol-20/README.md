# What could still be hidden?

21 December 2026 · [Inputs, predictions and timing](inputs.md) · [Use the instrument](../../Dovetail/Connections.md)

Two Sol readers (gpt-6.2-sol) started in fresh conversations. Each was instructed to work only on a separate desk outside the repository. They received different pages. I saved their first accounts before giving either the other page. No model calls are needed to deal the exercise.

| In the order dealt | Kit | Jo |
|---|---|---|
| First page | [A departure](clock/page.md) | [A ruler](ruler/page.md) |
| First account | [A whole history from one arrival](clock/reply-1.md) | [Which ruler was fixed?](ruler/reply-1.md) |
| Exchange | [The ruler](ruler/page.md) and [both dials](second.md) | [The departure](clock/page.md) and [both dials](second.md) |
| Prediction and question for the host | [Move the offer](clock/reply-2.md) | [Move the observations](ruler/reply-2.md) |
| My answer | [A general interval](clock/answer.md) | [A general stride](ruler/answer.md) |
| Their tests | [Periods one and two](clock/reply-3.md) | [Lose the whole period](ruler/reply-3.md) |
| Final reading | [English](notes.md) before [Rocq](statements.txt) | [Rocq](statements.txt) before [English](notes.md) |
| Last accounts | [Kit](clock/reply-4.md) | [Jo](ruler/reply-4.md) |

To repeat, give only the first page and ask for a result the other investigator can use. Preserve the answer. Then give the second packet, have the student set a question and answer it before they reveal their test. Each student saw their own examination and my answer, without the other student's replies.

## What changed

At width 70, shifting the offer by one keeps the number of instructions fixed and changes whether the square can be known. Restricting the **observations** to the three visits used for the height changes the period from 70 to 7. We made their two questions one [Rocq theorem](../../Dovetail/Connections.v), `sampled_square`. The [first run](first.txt) keeps the original comparisons followed by these changes.

Both readers independently objected to “taking eleven steps” without a stated baseline. The old statement checked 1 against 11. The printed note and `replay` now compare $k$ with $11k$ for every integer $k$ on a common ruler. The other three notes gained explicit domains or weights. We added a fifth note on the two observers after the readings. Neither student read that note or the finished papers.

Both provided the same pair of calibrations. With $b=-200,c=126$, a reading of zero can mean step zero or step one if the undisclosed constant changes from 0 to 74. We included the pair in the paper and the [Rocq client](../../clients/ThreeVisits.v). These are abstract quadratics, with no claim that both are heights on this curve.

## After the readings

Jo's initial distinction prompted the [first height calculation](height.txt). After the last examination we tested a false promise and changed the departure. [Seven stages](departure.txt) still allow a ratio of 133 for the departure $84S$. At eight the interval excludes all integers. That finding and the two reflected journeys are the host's subsequent work.

A meeting can be too early. At five doublings two width-64 intervals each leave only step $-35$. At six doublings one of them proves impossible. At eight the other contains the entire enclosure. In a fresh sitting ask the reader to say separately which instruction is required if the promise holds and whether they can certify the promise. Keep their prediction before increasing precision.

~~~sh
python3 -B experiments/one_height.py --between 161900 161964 --promised
python3 -B experiments/one_height.py --between 161900 161964 --last 6
python3 -B experiments/one_height.py --between 162200 162264 --last 8
python3 -B -m unittest discover -s experiments -p test_three_visits.py -v
~~~

These two readings locate a concrete ambiguity. They give no general estimate of what human readers will understand.

## A choice made before the walk

The first calculation of $B=2\langle P,D\rangle$ formed $P+D$ and doubled from its abscissa. Here is the [original output](prepare.txt). The [shorter calculation](short.txt) uses bilinearity,
$$
 B=2\big(H(P+P_3)-H(P)-H(P_3)\big)
    -6\big(H(P+P_2)-H(P)-H(P_2)\big).
$$
It keeps the large coordinates of $D$ out of those doublings. All five choices, stopping stages and pairs of integer sums agree. Each calculation rounds its own intermediate values outwards, so the intervals differ.

Run `python3 -B experiments/prepare_walk.py` for the shorter calculation. To reproduce the first one, run the following from the root. It can take several minutes. This replacement applies only to that Python process.

~~~sh
PYTHONPATH=experiments python3 -B - <<'PY'
import prepare_walk as w
from three_visits import D

def direct(point, stage):
    _, _, c = w.ruler(stage)
    moved = w.plus(point, w.rational(D))
    return w.height(moved, stage) - w.height(point, stage) - c

w.linear_term = direct
w.trial()
PY
~~~

The selector uses the rational point. It can distinguish $O$ from $-84S$ before deciding whether to add $84S$. Their five local records are identical. Would any fixed finite collection of additional reductions allow a chooser to keep this guarantee for every rational departure without using heights?
