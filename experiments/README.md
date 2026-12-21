# Try one calculation

Run these from the repository root with Python 3.9 or later. Each command prints its result and leaves the saved runs alone.

| Question | Command | Work with the answer |
|---|---|---|
| Can I name the square without knowing the step? | `python3 -B experiments/three_visits.py 35` | [Try shifting the offer or dropping arrivals](../Dovetail/Connections.md#boundary). |
| Did the promised height occur? | `python3 -B experiments/one_height.py --between 161900 161964 --last 5` | Try 6 doublings, then [a second interval](../reports/sol-20/README.md#after-the-readings). |
| Can I hide the departure? | `python3 -B experiments/one_height.py --departure` | [Give back every height](../paper/how-deep.md#19-where-did-i-start). |
| Can I choose a departure before the instruction? | `python3 -B experiments/prepare_walk.py O` | Try `-9 19` as the two coordinates, or [check the two bounding sums](../Dovetail/Connections.md#choose-before-moving). |
| Can I go east with a line missing? | `python3 -B experiments/two_squares.py --strip -3 2` | [Rowan's examination](../reports/sol-19/numbers/reply-2.md). Try seven lines instead. |
| Which receipts force a date? | `python3 -B experiments/depth.py 13 19 --below 8 --exclude 3` | [Try it by hand](../paper/how-deep.md#14-keep-the-date), then change the index bound. |
| Can two positions on page five recover a missing page? | `python3 -B experiments/other_end.py --rivals -1 1` | [Change both sites](../paper/README.md#start-at-the-other-end) or [try a third](../paper/start-at-the-other-end.md#12-may-i-charge-for-the-positions). |
| Can the same visits agree at 13 and 19? | `python3 -B experiments/sheets.py --pair 2 40 0` | Change the first argument to 1. [Recover the witnesses](../teaching/first.md) or [use the path library](crossings/__init__.py). |
| When can we date the last change? | `python3 -B experiments/dated389.py` | Compare the [scheduled releases](../notes/389.md) with the [saved run](../notes/389-run.txt). |
| Which ten replies can complete the record? | `python3 -B experiments/which_descent.py` | [Change the prescribed point at 17](../paper/which-ten.md#1-one-sign-at-each-prime). |
| Can I tell which way we came back? | `python3 -B reports/hints/reader.py 5 T` | Change T to R. [Play a book](../onboarding/README.md#which-return) before opening the [dealer's calculation](hints.py). |
| Can I keep another prime? | `python3 -B experiments/another.py` | [Keep the point or the multiplier](../paper/README.md#keep-one-more-prime). |

For the hypotheses and a control that should fail, open the [ledger](../CLAIMS.md) or the corresponding `test_*.py`. To run one set of tests, select its filename.

~~~sh
python3 -B -m unittest discover -s experiments -p test_sheets.py -v
~~~

[Proofs and Lean examples](../paper/README.md#using-an-operation) · [Other replays](../paper/README.md#what-to-replay) · [Full offline check](../README.md#reproduce)
