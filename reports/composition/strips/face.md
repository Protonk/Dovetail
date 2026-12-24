# Which face goes up?

I want two operators who receive the same strip at different starting marks
or on opposite faces to print the same word. My first choice is to take the
alphabetically first clockwise word on each face, with A before B. Keep the
present face if its word comes first, turn the strip if the other wins,
and use either face on a tie. Start printing at a mark giving the winning
word. The instrument reports the face decision alone.

I expect moving the starting mark to preserve the decision and flipping
the strip to exchange keep and turn. Empty and uniform strips tie.
AABABB should give keep and its reverse turn, since AABABB precedes
AABBAB. The shorter report tells the operator whether the face matters.
It loses the direction on that pair.
