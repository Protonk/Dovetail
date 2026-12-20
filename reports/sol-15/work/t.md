# Visible dimension application

Replay: from the Dovetail root, run `lake env lean reports/sol-15/work/T.lean`. It ran successfully on the first attempt, with exit code 0 and no diagnostics.

Only Dovetail/VisibleDimension.lean was imported as a project module. I treated today's stage as an arbitrary natural number n; tomorrow is n+1. The reading is encoded by 4 ≤ dim n ≤ 4+loss, and the promise is ∀ i, n ≤ i → 4 ≤ dim i. Every step is assumed nonincreasing and parity preserving, expressing even drops.

- With loss one, the starting cap and odd parity are propagated to today by induction. Today's actual dimension is a member of the library candidate list. The explicit candidate 5 is also a member; uniqueness gives today's dimension 5. Since 5 < 4+2, the library's stable theorem gives dim m = 5 for every m≥n, including tomorrow.
- With loss three, today and every later stage have dimension 5 or 7. At any stage k≥n when dimension 5 is reached, the same stable theorem gives dimension 5 for all m≥k.
- The three-loss assumptions permit a stream that is 7 today (stage 1) and 5 tomorrow (stage 2), as well as one that stays 7 indefinitely. Both concrete streams satisfy the assumptions, verified in Lean. Thus the dimension need not be stable and no date for the possible drop is supplied by the reading.

Friction: the stream invariant relating the current parity and cap to stage zero is not exposed directly. I wrote a short local induction to bridge the gap before applying membership and uniqueness. Everything else worked readily. Loss is an upper bound as described by the library; the four visible dimensions are accounted for numerically, with no additional model for the observation.

The file uses no axioms, sorry or native_decide. No repository files were changed.
