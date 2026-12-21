"""Transport two forced actions through a common even error in exact reports."""
from fractions import Fraction as F

from four_marks import generated, replies
from paired import coordinates, label
from three_visits import add, scale
from transport import M0, R, absolute, calibration

MODELS = (generated([(0, 1)]), generated([(4, 1)]))
SYNTHETIC_C = 126
SYNTHETIC_U = -133*SYNTHETIC_C+14


def reading(point):
    a, b, w = coordinates(point)
    return label(a, b), w


def forced_actions(model, n):
    first, second = (M0, add(scale(2, M0), scale(n, R)))
    choices = [replies(model, reading(p)) for p in (first, second)]
    if any(len(actions) != 1 for actions in choices):
        raise ValueError("both actions must be forced")
    return tuple(int(actions[0]) for actions in choices)


def coefficient(actions):
    eps, eta = actions
    return eta-2*eps


def transport_box(n, actions, stage=8):
    u, c = calibration(stage)
    return c.scale(n)+u.scale(coefficient(actions))


def synthetic_q(t, T, a=0, c=SYNTHETIC_C):
    t = F(t)
    return F(a)+T*t-c*t*t


def predicted_signed(values, radius):
    """Recover the odd coefficient from readings ordered at -radius,+radius."""
    radius = F(radius)
    if radius <= 0:
        raise ValueError("positive radius required")
    minus, plus = map(F, values)
    return (plus-minus)/(2*radius)


def synthetic_readings(T, radius, *, center=0, corrupt=False, reverse=False):
    # A constant a is immaterial because the reader only subtracts.
    sites = (F(center)-radius, F(center)+radius)
    values = tuple(synthetic_q(t, T, a=7)+(1+t*t if corrupt else 0) for t in sites)
    return values[::-1] if reverse else values


def replay():
    for n in (0, 280):
        for model in MODELS:
            actions = forced_actions(model, n)
            k = coefficient(actions)
            exact_T = n*SYNTHETIC_C+k*SYNTHETIC_U
            box = absolute(transport_box(n, actions))
            print("n", n, "actions", actions, "certified magnitude in millionths", box.units(6))
            for radius in (1, 2):
                truthful = synthetic_readings(exact_T, radius)
                false = synthetic_readings(exact_T, radius, corrupt=True)
                reversed_false = synthetic_readings(exact_T, radius, corrupt=True, reverse=True)
                assert all(x != y for x, y in zip(truthful, false))
                assert all(x != y for x, y in zip(truthful, reversed_false))
                recovered = predicted_signed(false, radius)
                assert recovered == exact_T
                assert predicted_signed(reversed_false, radius) == -exact_T
                print("synthetic radius", radius, "true", truthful, "false", false,
                      "magnitude recovered", abs(recovered))

    far = [absolute(transport_box(280, forced_actions(h, 280))) for h in MODELS]
    assert far[0].lo > far[1].hi
    print("stage-eight intervals distinguish these two models")
    true_T = 280*SYNTHETIC_C+SYNTHETIC_U
    misplaced = synthetic_readings(true_T, 2, center=1, corrupt=True)
    print("misplaced midpoint recovers", predicted_signed(misplaced, 2),
          "instead of", true_T)


if __name__ == "__main__":
    replay()
