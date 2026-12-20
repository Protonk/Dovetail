# Moving the two references

Inputs fixed on 20 December 2026 for [Which Ten? §13](which-ten.md#what-can-we-forget-together). Use the [previous text](https://github.com/Protonk/Dovetail/blob/4b9e9f1b36b5a1f12e3e0a6d86ec8f236a27a9a8/paper/which-ten.md#exchange-the-two-rows), [eight squares](../reports/fable-06/README.md) and [two reviews](../reports/sol-17/README.md). Keep the original game references fixed at $x=X_4$ and the first $y$ in the order of `which_square.py`.

On $Y'^2=X'^3-3dX'^2-1264d^2X'+18496d^3$, $d=118081$, label the four basis vectors by $1,2,4,8$ in order. Add by exclusive or. Use the descent and comparison rows in §§10–13. Work exactly with classes and points. There is no analytic truncation.

* Announce a nonempty set of ordered pairs of permitted net shifts before choosing a start. Use every permitted pair with every original offset and either R or T on return. A past word of known decisions is allowed. Earlier openings at 263 are public. No earlier return at 1321 is public.
* Shift only the reviewers' references through 4. At 47 and 233 compare the full multiples by 14 and 61 respectively. The opening and return compare abscissae of the multiples by 15 at 263 and by 81 at 1321 against the fixed game references. Distinguish infinity. Zero always means same. Print in order 47, 233, 263, 1321.
* Enumerate all pairs and all publications before using the proposed correction. Count compatible starts and decisions. Test the two shifts by 1 jointly, each alone, and an unannounced common negation. Test a publication between the two changes. Compare independent choices with a response to the first choice.
* Form the squares by actual walks. Join their labels using the rational classes 1 and 8. Compare the resulting components with the old reading at 13. Try the same reachability test after replacing the two-dimensional space modulo the radical by an abstract alternating space of dimension four.

[First enumeration](movements-first.txt) · [Experiment](../experiments/joint_moves.py) · [Checks](../experiments/test_joint_moves.py)

## A change of order after the first run

20 December 2026. Keep the same equation and visits. Let 47 compare against $X$ and send the private result to 233. Have 233 add $j(P_1)$ to the reference exactly when that result is 1. Erase the first result and the reference change. Enumerate the eight three-bit cards in order 233, 263, 1321. Require a unique answer on each and try to reconstruct the discarded message. As a control, allow the same shifts with every start.

First run of the change of order, 20 December 2026. The first three columns are the public card. For each instruction count the starts, then list the private messages still possible.

~~~text
233 263 1321   R   T   possible private messages
  0   0    0   4   0   [0, 1]
  0   0    1   0   4   [0, 1]
  0   1    0   0   4   [0, 1]
  0   1    1   4   0   [0, 1]
  1   0    0   0   4   [0, 1]
  1   0    1   4   0   [0, 1]
  1   1    0   4   0   [0, 1]
  1   1    1   0   4   [0, 1]
~~~

Run `python3 -B experiments/joint_moves.py --pass-review --marks 000` for two witnesses. Compare `--allow 0,0 0,1 --marks 0000` when the second reviewer can make either choice on every start. The [tests](../experiments/test_joint_moves.py) use both rules on all cards.
