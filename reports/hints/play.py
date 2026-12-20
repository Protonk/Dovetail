"""Deal a fixed series one page at a time. Give the reader rules.md and stdout.
Keep the desk with the author. The audit is available after the last solution.
"""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "experiments"))
from hints import RULES, Schedule, history, possibilities
sys.path.pop(0)

CALLS = ("R", "T", "?", "guess-R", "guess-T", "pass")


def save(path, **record):
    with path.open("x", encoding="utf-8") as out:
        json.dump(dict(utc=datetime.now(timezone.utc).isoformat(), **record),
                  out, ensure_ascii=False, indent=2)
        out.write("\n")


def deal(desk, plan, root, word):
    # Validate the full schedule before creating a new desk.
    list(history(plan, root, word))
    desk.mkdir(parents=True, exist_ok=False)
    save(desk / "author.json", rule=plan.rule, switch=plan.switch, root=root, word=word)


def sealed(desk):
    series = json.loads((desk / "author.json").read_text())
    word = series["word"]
    while (more := desk / f"after-{len(word):04}.json").exists():
        word += json.loads(more.read_text())["word"]
    return Schedule(series["rule"], series["switch"]), series["root"], word


def extend(desk, more):
    _, _, word = sealed(desk)
    if not (desk / f"{len(word):04}-last.json").exists():
        raise ValueError("Finish this deal first")
    if not more or set(more) - set("RT"):
        raise ValueError("Append a nonempty word in R,T")
    save(desk / f"after-{len(word):04}.json", word=more)


def score(call, options, actual):
    if call == "pass":
        return "no claim"
    if call.startswith("guess-"):
        return "correct guess" if call[-1] == actual else "incorrect guess"
    if call == "?":
        return "both possible" if len(options) == 2 else "missed deduction"
    if call != actual:
        return "wrong answer"
    return "forced" if len(options) == 1 else "right but unforced"


def show(desk, reply=None, audit=False):
    """Reconstruct the whole public archive. Save a response before turning a page."""
    plan, root, word = sealed(desk)
    text = [f"Rule {plan.rule}. " + (f"Close at 1321 from book {plan.switch} onward."
                                    if plan.switch else "Close at 263 throughout.")]
    for i, (opening, hint, actual, trials) in enumerate(
            history(plan, root, word), 1):
        marks = [f"{when} at {p} = {bit}" for (when, p), bit in zip(plan.hints(i), hint)]
        text.append(f"\nBook {i}. Opening at 263 = {opening}. Hint " +
                    (", ".join(marks) if marks else "withheld") + ".")
        for stage in ("early", "last"):
            if stage == "last":
                text.append(f"Last mark at {plan.last_prime(i)} = {actual.last}.")
            file = desk / f"{i:04}-{stage}.json"
            if not file.exists():
                if audit:
                    raise ValueError("Finish the series before opening the audit")
                if reply is None:
                    text.append(f"Record {i} {stage} with R, T, ?, guess-R, guess-T or pass.")
                    return "\n".join(text)
                number, phase, call, note = reply
                if (number, phase) != (i, stage) or call not in CALLS:
                    raise ValueError(f"Expected book {i} {stage} and one of {CALLS}")
                save(file, book=i, stage=stage, call=call, note=note)
                reply = None
            posted = json.loads(file.read_text())
            text.append(f"Reader ({stage}) {posted['call']}")
            if audit:
                last = None if stage == "early" else actual.last
                options = possibilities(trials, last)
                text.append("  " + score(posted["call"], options, actual.answer))
                for choice in sorted(options):
                    t = next(t for t in trials if t.answer == choice and
                             (last is None or t.last == last))
                    text.append(f"  {choice} fits from initial offset {t.root}.")
        text.append(f"Solution {actual.answer}.")
        if audit:
            text.append(f"  Played {actual.departure} -> {actual.middle} -> {actual.end}")
    if reply:
        raise ValueError("This deal is complete")
    text.append("\nEnd of deal. Further returns are allowed.")
    return "\n".join(text)


def sit(desk):
    """Play or resume at a shared keyboard, saving even a partial reading."""
    print(show(desk))
    _, _, word = sealed(desk)
    for i in range(1, len(word)+1):
        for stage in ("early", "last"):
            if (desk / f"{i:04}-{stage}.json").exists():
                continue
            while True:
                call = input("Your call (or pause) > ").strip()
                if call == "pause":
                    return
                if call in CALLS:
                    break
                print("Choose from", *CALLS)
            print(show(desk, (i, stage, call, "")))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="action", required=True)
    for name in ("deal", "answer", "view", "audit", "extend", "sit"):
        cmd = sub.add_parser(name)
        cmd.add_argument("desk", type=Path)
        if name == "deal":
            cmd.add_argument("rule", choices=RULES)
            cmd.add_argument("--root", type=int, default=11, help="initial offset, 0 to 15")
            cmd.add_argument("--word", default="TRRT", help="one R or T for each book")
            cmd.add_argument("--switch", type=int, default=0, help="first 1321 ending, 0 for none")
        if name == "answer":
            cmd.add_argument("book", type=int)
            cmd.add_argument("stage", choices=("early", "last"))
            cmd.add_argument("call", choices=CALLS)
            cmd.add_argument("--note", type=Path, help="optional file with the reader's original account")
        if name == "extend":
            cmd.add_argument("word")
    args = p.parse_args()
    reply = None
    try:
        if args.action == "deal":
            deal(args.desk, Schedule(args.rule, args.switch), args.root, args.word)
        if args.action == "extend":
            extend(args.desk, args.word)
        if args.action == "sit":
            sit(args.desk)
            return
        if args.action == "answer":
            reply = (args.book, args.stage, args.call, args.note.read_text() if args.note else "")
        print(show(args.desk, reply, args.action == "audit"))
    except EOFError:
        print("Paused.")
    except (ValueError, OSError) as exc:
        p.error(str(exc))


if __name__ == "__main__":
    main()
