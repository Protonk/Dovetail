"""One host, one marked sheet. Only the terminal transcript goes to a reader."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import secrets

from lantern import read

RULES = Path(__file__).resolve().parents[1]/"onboarding/lantern/reader.md"
HINT = ("Spend five units to reach the middle mark. How much of the second step "
        "can you cover with what remains, without leaving the paper? "
        "Decide whether a tie there would distinguish the two accounts.")
SIDES = ("fold", "roll")


def deal(path, side=None):
    if side is None:
        side = secrets.choice(SIDES)
    if side not in SIDES:
        raise ValueError("unknown sheet")
    with path.open("x") as out:
        print(json.dumps({"sheet": side}), file=out)


def move(side, history, command):
    """A move has a visit number. A measurement also has a walk coordinate."""
    words = command.strip().split(maxsplit=1)
    action, arg = (words + ["", ""])[:2]
    actions = [e["action"] for e in history]
    event = {"visit": len(history)+1, "action": action, "message": command}
    if "open" in actions:
        raise ValueError("the sheet has been shown")
    if len(actions) < 2:
        expected = ("early", "rival")[len(actions)]
        if action != expected or not arg:
            raise ValueError("first save " + expected + " and your account")
    if action in ("early", "last"):
        if not arg or arg.split()[0] not in (*SIDES, "?") or action in actions:
            raise ValueError("give one call of fold, roll or ?")
        event["call"] = arg.split()[0]
        answer = "Call saved."
    elif action == "rival" and "rival" not in actions:
        answer = "Rival saved. Permission to lift is now available on either sheet."
    elif action == "hint" and not arg and "hint" not in actions and "last" not in actions:
        answer = HINT
    elif action in ("flat", "lift"):
        try:
            t = F(arg)
        except (ValueError, ZeroDivisionError):
            raise ValueError("give a rational fraction of the second step") from None
        prior = max((F(e["t"]) for e in history if "t" in e), default=F(0))
        if not prior <= t <= 1:
            raise ValueError("stay at the current mark or move forward, through 1")
        event["t"] = str(t)
        answer = "reaches" if read(side, t, action == "lift") else "short"
    elif action == "note" and arg:
        answer = "Note saved."
    elif action == "open" and not arg and "last" in actions:
        answer = "The host gave you the " + side + "."
    else:
        raise ValueError("try the commands on the reader's page")
    return dict(event, answer=answer)


def sit(path):
    with path.open() as stream:
        side = json.loads(next(stream))["sheet"]
        history = [json.loads(line) for line in stream]
    print(RULES.read_text())
    for e in history:
        print(e["visit"], e["message"], "→", e["answer"])
    while not history or history[-1]["action"] != "open":
        try:
            line = input(f"{len(history)+1}> ")
        except EOFError:
            return
        if line.strip() == "pause":
            return
        try:
            event = move(side, history, line)
        except ValueError as error:
            print(error)
            continue
        with path.open("a") as out:
            print(json.dumps(event), file=out)
        history.append(event)
        print(event["answer"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="mode", required=True)
    new = sub.add_parser("deal")
    new.add_argument("file", type=Path)
    new.add_argument("--sheet", choices=SIDES)
    sub.add_parser("sit").add_argument("file", type=Path)
    args = parser.parse_args()
    if args.mode == "deal":
        deal(args.file, args.sheet)
    else:
        sit(args.file)
