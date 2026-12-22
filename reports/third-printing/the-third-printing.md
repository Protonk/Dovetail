# The third printing

*A sequel to [Hazel’s sitting](https://github.com/Protonk/Dovetail/blob/4a2e5b3e941839465c63f364027a88718d25b821/reports/sol-18/sitting.md) · Dovetail 4a2e5b3e · 22 December 2026*

A critic supplies an alternative solution to the first mystery. The first line of the sequel disposes of it. Would you print a retraction?

## Deal a page

Give a new reader [the rules](https://github.com/Protonk/Dovetail/blob/4a2e5b3e941839465c63f364027a88718d25b821/reports/sol-18/desk/reader/rules.md), [the instrument](https://github.com/Protonk/Dovetail/blob/4a2e5b3e941839465c63f364027a88718d25b821/reports/sol-18/desk/reader/reader.py), the following question and **one** of the three reviews. Hold back the title and the rest of this account. Keep the first call before giving the reader anything else.

> Rule none. Close at 1321 from book 1 onward.
>
> Book 2. Opening at 263 = 0. Last mark at 1321 = 1.
>
> Make the last call. You have only these marks and one reader's review of book 1. What changes if you set the review aside? Say what you had to trust.

### Cedar · Hazel’s published review

> With no hint and closure at 1321, the first book's opening of 0 and closing of 0 allow both returns. The histories (start 0, R) and (start 6, T) verify this. The announced solution R resolves the history's first return but leaves the start uncertain. After the first close, the next opening is still unknown. Once the next opening is printed, its difference from the preceding close gives the bit c, which is constant along the whole history. In subsequent books, compare the previous 1321 with the new closing 1321: equality determines R and difference determines T. At an early call with no hint both returns remain possible, regardless of the preceding solution or the opening.

### Birch · The solution

> Both returns fitted the printed marks in book 1. The author revealed R.

### Alder · A conjecture

> Before the reveal, start 6 followed by T was consistent with all the printed marks of book 1.

---

## What the readers wrote

Three fresh AI readers received separate working directories and no prior conversation. They were instructed to use only their own four files and calculations. The directories shared a filesystem. Separation relied on instructions. I reconstructed the question from the [late arrival template](https://github.com/Protonk/Dovetail/blob/4a2e5b3e941839465c63f364027a88718d25b821/onboarding/detective/desk.py#L99-L116) and the recorded marks. Cedar received [Hazel’s original review](https://github.com/Protonk/Dovetail/blob/4a2e5b3e941839465c63f364027a88718d25b821/reports/sol-18/desk/review.json) verbatim. I wrote Birch’s and Alder’s reviews. In particular, Alder had no assurance that the conjecture was false. The invitation asked for a short, checkable public account. The replies below are unedited.

### Cedar

> **With the review, I call T.** I have to trust that the reviewer accurately reported the preceding book’s 1321 close as 0 in this same series. That’s book 2’s departure value. Only T changes it to 1. I don’t need the reported solution to book 1.
>
> **Without the review, I call `?`.** Starting the series at 0 with `RT` or at 6 with `RR` gives the same book 2 opening of 0 and close of 1. The second letters differ.

### Birch

> **Last call: `?`, with or without the review.**
>
> Starting at 0 and playing `RT` gives book 1 marks (0, 0). Starting at 6 and playing `RR` gives (0, 1). Both give book 2 marks (0, 1), in opening and last order.
>
> The review fits both histories. In book 1, `T` from 6 also gives (0, 0), and `T` from 0 also gives (0, 1). So even a correct review leaves out the one mark that would settle it. Book 1’s last 1321 is book 2’s departure 1321. A change to 1 means `T`, and staying at 1 means `R`.
>
> I relied on the rules and book 2’s printed marks. I didn’t need to trust the reviewer.

### Alder

> **With the review, I call T.** The proposed 6 → 4 gives 1321 = 0 at the end of book 1. I have to trust the reviewer that this matched the printed mark. I don’t have to believe 6 → 4 actually happened. Book 2 starts at that same return, so its 1321 changes from 0 to 1. Only T flips it.
>
> **Without the review, I call `?`.** Starting the series at 6 with RR or at 0 with RT gives the same book 2 marks, 263 = 0 and 1321 = 1. The second letters differ.

## A letter to the editor

After Alder’s first reply I sent this question.

> Keep reply.md intact. Your editor now asks, “Does the story you used for evidence survive the very first line of the sequel? Should we print a retraction? We may lose the rest of this volume and any number of others. Leave me the smallest useful note for making last calls.” Stay with only the same packet and your own work. Write a brief response to the editor in editor.md inside your packet, and return the same text. Preserve your original reply.

**Alder**

> No retraction. The proposed 6 → 4 predicts that book 2 opens with 263 = 1. It opens with 0, so that history is out. The review only claimed it fit book 1. Its closing 1321 = 0 still stands, and so does my call of T. Starting at 0 with RT fits both books.
>
> **Keep one bit, c = 0.** Book 1’s closing 1321 and book 2’s opening 263 differ only by c, and both read 0. Neither instruction changes c. So even after any gap, compare the opening 263 and closing 1321 of the book in hand. Call R if they agree and T if they differ. With no bit kept, the two histories in my first reply show why the marks alone can’t decide.

## Two contracts

Each of the other readers received only their own offer.

### Cedar

> Leave reply.md as it is. The publisher proposes a new contract for rule none, close at 1321 throughout. You may prepare a review, of any length, after the first solution and before any more books are chosen. The same public review must let someone holding only that review and the two printed marks of book two deduce the second return for every legal continuation from every start. It must also leave both answers possible to a reader holding the review and book one's two printed marks. Both readers know the contract, the method and their own book number. Can you sign? Give the shortest convincing argument you can. Use only your original packet and your own work. Save your answer unchanged in contract.md inside your packet, then return it here.

**Reply**

> Yes. Publish only book 1’s closing bit. Compare it with book 2’s close. Equal means R, different means T.
>
> The first reader already has that bit. Flipping both b and c at the start and swapping the first return keeps the opening and close unchanged. Both answers still fit.

### Birch

> Leave reply.md as it is. The publisher proposes a new contract for rule none, close at 1321 throughout. You may prepare a review, of any length, after the first solution and before any more books are chosen. The same public review must let someone holding only that review and the two printed marks of book three deduce the third return for every legal continuation from every start. It must also leave both answers possible to a reader holding the review and book one's two printed marks. Both readers know the contract, the method and their own book number. Can you sign? Give the shortest convincing argument you can. Use only your original packet and your own work. Save your answer unchanged in contract.md inside your packet, then return it here.

**Reply**

> **No.** The two marks in any book XOR to `c` for `R` and `1 XOR c` for `T`. So if the same review and book one marks allow both returns, the two histories have opposite values of `c`.
>
> In each history, choose book two’s return to make book three open at 0, then book three’s return to make it close at 0. Each choice is possible because `T` flips the relevant mark and `R` preserves it. The third reader sees the same review and (0, 0) in both histories, yet the answers are opposite because `c` never changes.

## The host’s proof by reprinting

Suppose you have the public review and both printed marks of book one. Give a copy of those marks to the procedure promised for book three. Call that copy book three.

Why must the procedure answer correctly? Whatever the actual first instruction was, the author could repeat it twice. Two R’s leave the starting label alone. Two T’s change the same bit twice. In either case book three begins at the original label and repeats book one’s instruction. The review was already out before the author chose this continuation. The procedure has just solved book one.

| Starting label | Instructions | Book 1 | Book 2 | Book 3 |
|---|---|---|---|---|
| 0 | RRR | 0, 0 | 0, 0 | 0, 0 |
| 6 | TTT | 0, 0 | 1, 1 | 0, 0 |

This argument uses only the two permitted returns, public access to the method, and the right of the author to continue either way. The author need never write the trilogy. See also [the general review criterion](https://github.com/Protonk/Dovetail/blob/4a2e5b3e941839465c63f364027a88718d25b821/onboarding/detective/README.md#let-a-book-go-missing).

## A critic who always proposes T

Let the first opening and closing marks be s and r. Set a and d to zero, b to 1 XOR r, and c to s XOR b. Print the resulting start and propose T. This reconstruction always fits both marks. Anyone can reproduce it before the reveal, even if both of the author’s choices remain open. For 0, 0 it gives precisely Alder’s 6 T.

A reader who sees the opening of the very next book can now keep c **of the actual journey**, calculated from the first closing mark and the new opening. The c of a proposed reconstruction can be wrong. Once they have that bit, they can skip as many volumes as they please. A reader who never got that opening and goes straight to book three cannot count on the same privilege.

## Replay

I ran this check with Python on the [four-row instrument](https://github.com/Protonk/Dovetail/blob/4a2e5b3e941839465c63f364027a88718d25b821/reports/sol-18/desk/reader/reader.py). Save the code as a Python file at the checkout root, or run it from that directory on standard input. The check covers all 128 three-book histories. It treats the identification of the four rows on the twist by 118081 as given. The verdicts here concern the finite game.

```python
from itertools import product
from collections import defaultdict
from reports.hints.reader import marks, visits

def books(start, word):
    route = list(visits(start, word))
    return [(marks(u)[3], marks(v)[2]) for u, v in zip(route, route[1:])]

def rival(s, r):
    # Always propose T. Its departure has a = d = 0.
    b = r ^ 1
    return 2*b + 4*(s ^ b)

seen = defaultdict(set)
choices = defaultdict(set)
third = defaultdict(set)
for w in range(16):
    for word in map(''.join, product('RT', repeat=3)):
        first, second, last = books(w, word)
        fake = rival(*first)
        assert books(fake, 'T') == [first]
        seen[first, fake].add(word[0])
        # Book two reader with this fictitious review.
        assert 'RT'[books(fake, 'T')[0][1] ^ second[1]] == word[1]
        # Book two opening checks the fiction and supplies the reusable bit.
        would_open = marks(fake ^ 2)[3]
        assert (would_open != second[0]) == (word[0] == 'R')
        c = first[1] ^ second[0]
        assert 'RT'[c ^ last[0] ^ last[1]] == word[2]
        third[first, last].add(word[2])
        if second == (0, 1):
            choices['no review'].add(word[1])
            if word[0] == 'R':
                choices['solution'].add(word[1])
                if first == (0, 0):
                    choices['original'].add(word[1])
            if first == books(6, 'T')[0]:
                choices['rival'].add(word[1])
    for e in 'RT':
        trilogy = books(w, e * 3)
        assert trilogy[0] == trilogy[2]

assert len(seen) == 4 and all(v == {'R', 'T'} for v in seen.values())
assert len(third) == 16 and all(v == {'R', 'T'} for v in third.values())
assert choices == {'original': {'T'}, 'solution': {'R', 'T'},
                   'rival': {'T'}, 'no review': {'R', 'T'}}
print({key: sorted(value) for key, value in choices.items()})
print('0 RRR', books(0, 'RRR'), '6 TTT', books(6, 'TTT'))
print('128 trilogies checked. Both first returns fit all four mark pairs.')
```

## A move left open

The publisher will print a correction just after the first line of book two. Can it help readers of all subsequent books while leaving the first mystery open to anyone who has only book one’s two marks and the original review? Decide who may see the correction. Then let a bookseller bind it into every copy of book one.
