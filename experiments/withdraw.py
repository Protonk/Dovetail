"""Does one retraction undo coverage at a split prime? Turns start at 1.

Inputs are already verified positions. No outside clock. Queries specify one
valid turn of the entire history and leave the stored state unchanged.
"""
from itertools import product


def advance(state, letter):
    if not state:
        return ("run", letter, 1)
    if state[0] == "secure":
        return state
    tag, a, b = state
    if tag == "run":
        if a == letter:
            return ("run", a, b+1)
        if b == 1:
            return ("pair", a, letter)
        return ("exception", a, b+1)
    if tag == "pair":
        if letter == a:
            return ("exception", a, 2)
        if letter == b:
            return ("exception", b, 1)
        return ("secure",)
    if tag == "exception":
        return state if letter == a else ("secure",)
    raise ValueError("unrecognized state")


def answer(state, omit=None):
    if not state or state[0] == "run":
        return False
    if state[0] == "pair":
        return omit is None
    if state[0] == "exception":
        return state[2] != omit
    return True


def read(history):
    state = ()
    for letter in history:
        state = advance(state, letter)
    return state


def row(word):
    # Reference implementation, allowed to reread the entire history.
    return (len(set(word)) >= 2,) + tuple(len(set(word[:i]+word[i+1:])) >= 2
                                        for i in range(len(word)))


def count(n):
    """Separate every pair of distinct states with at most one more letter."""
    letters = range(3)
    rows, states, continuations = set(), {}, {}
    for word in product(letters, repeat=n):
        s = read(word)
        r = row(word)
        assert (answer(s),) + tuple(answer(s,i) for i in range(1,n+1)) == r
        rows.add(r)
        future = (r,) + tuple(row(word+(x,)) for x in letters)
        assert states.setdefault(s, future) == future
        assert continuations.setdefault(future, s) == s
    return len(rows), len(states)


if __name__ == "__main__":
    print("turns histories final_rows continuing_states")
    for n in range(3,9):
        print(n, 3**n, *count(n))
