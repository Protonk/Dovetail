# My answer

Yes. Start at the tip of the four-unit walk followed by a three-unit step at either +60° or −60°, with the 60° magnitude known. Let the operation be to choose and take the closer of a one-unit step north and one-unit step south. I have to know the sense of the angle to choose the step, because exactly one choice minimizes the final distance for each input and the choices are opposite.

In both cases the correctly performed operation has result (38-3\sqrt3) when I report the squared distance. I even get the same final circle. Someone who knows everything about the problem except the sign of the turn cannot distinguish the two inputs from the result.

I tried breaking the example three ways.

- I could calculate the number (38-3\sqrt3) without knowing the angle's sign. This only returns the answer to the minimum-value problem. It does not perform the required move.
- I could try a fixed northward choice. For the positive turn it produces squared distance (38+3\sqrt3); for the negative turn it achieves the minimum. Thus no fixed choice works in both cases. A randomized direction cannot guarantee correctness either.
- If I also report the action taken, or the point where I ended up, the result reveals the sign. Thus the information loss is relative to the specified answer (squared radius), which deliberately does not describe the whole operation.

Strictly I only need a bit of angular information, namely the sign. If the question calls for an entire continuously variable angle, imagine instructing a machine to return exactly one unit toward the center from an unknown point on a circle of radius five. It must select the inward unit displacement according to the point's bearing. All correct performances report radius four. Equality in the reverse triangle inequality makes the direction unique. A radial guide could implement this without extracting a numerical angle, but then the geometry supplies precisely the directional information needed by the operation. That seems to be the actual requirement, not that an angle be explicitly represented as a number.
