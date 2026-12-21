"""Host one reading of Which return? Only reader/ and the current page go out."""
import argparse
import json
from pathlib import Path
import re
import shutil
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from reports.hints import play
sys.path.pop(0)

CALLS = {"1-early", "1-last", "2-early", "2-last"}


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def questions():
    parts = (HERE / "pages.md").read_text(encoding="utf-8").split("\n## ")[1:]
    pages = dict(part.strip().split("\n\n", 1) for part in parts)
    paper = (ROOT / "paper/which-ten.md").read_text(encoding="utf-8")

    def passage(first, stop):
        start = paper.index("\n## " + first + "\n")
        return paper[start:paper.index("\n" + stop, start)].replace("<!-- page -->", "").strip()

    # Keep the arithmetic on the page. Don't send readers to other files.
    lines = [passage("Exchange the two rows", "## Keep one ordinate"),
             passage("Can I change the instruction?", "**Take four steps"),
             passage("Must I uncover a class?", "Call the four answers")]
    for section in lines:
        pages["curve"] += "\n\n" + re.sub(r"\[([^]]+)\]\(https://[^)]+\)", r"\1", section)
    return pages


def prepare(run):
    pages = questions()
    run.mkdir(parents=True, exist_ok=False)
    packet = run / "reader"
    packet.mkdir()
    for name in ("rules.md", "reader.py"):
        shutil.copyfile(ROOT / "reports/hints" / name, packet / name)
    play.deal(run / "books", play.Schedule("none", 1), 0, "R")
    play.save(run / "pages.json", pages=pages)


def entry(run, key):
    if key in CALLS:
        number, stage = key.split("-")
        return run / "books" / f"{int(number):04}-{stage}.json"
    return run / (key + ".json")


def current(run):
    pages = load(run / "pages.json")["pages"]
    return next(((k, v) for k, v in pages.items() if not entry(run, k).exists()), (None, None))


def show(run):
    key, text = current(run)
    if key is None:
        return "Sitting complete. Keep the desk for the next book."
    if key in CALLS or key in ("review", "solution"):
        text = play.show(run / "books") + "\n\n" + text
    if key == "test":
        text = "My prediction\n\n" + load(entry(run, "prediction"))["text"] + "\n\n" + text
    return f"## {key}\n\n{text}"


def take(run, key, text, call=None):
    expected, _ = current(run)
    if key != expected or not expected:
        raise ValueError(f"Expected {expected or 'no further reply'}")
    if not text.strip():
        raise ValueError("Save the original reply, even if it was only a pass")
    if key in CALLS:
        number, stage = key.split("-")
        play.show(run / "books", (int(number), stage, call, text))
    else:
        if call is not None:
            raise ValueError("This page takes prose only")
        play.save(entry(run, key), text=text)
        if key == "review":
            play.extend(run / "books", "T")


def note(run, kind, text):
    key, _ = current(run)
    if not text.strip():
        raise ValueError("Missing note")
    number = len(list(run.glob("note-*.json"))) + 1
    play.save(run / f"note-{number:04}.json", before=key, kind=kind, text=text)


def late(run, target, book=2):
    """A new reader has no access to the first archive except via the review."""
    if book < 2 or not (run / "books" / f"{book:04}-last.json").exists():
        raise ValueError("Choose a later book with a recorded last call")
    plan, root, word = play.sealed(run / "books")
    opening, _, actual, _ = next(page for i, page in enumerate(
        play.history(plan, root, word), 1) if i == book)
    review = load(entry(run, "review"))["text"]
    target.mkdir(parents=True, exist_ok=False)
    for name in ("rules.md", "reader.py"):
        shutil.copyfile(run / "reader" / name, target / name)
    (target / "review.txt").write_text(review, encoding="utf-8")
    (target / "question.md").write_text(
        f"Rule none. Close at 1321 from book 1 onward.\n\n"
        f"Book {book}. Opening at 263 = {opening}. Last mark at 1321 = {actual.last}.\n\n"
        "Make the last call. You have only these marks and one reader's review of book 1. "
        "What changes if you set the review aside? Say what you had to trust.\n",
        encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="action", required=True)
    for action in ("prepare", "show", "take", "note", "late"):
        command = subs.add_parser(action)
        command.add_argument("run", type=Path)
        if action == "take":
            command.add_argument("page", help="save this page's reply from stdin")
            command.add_argument("call", nargs="?", choices=play.CALLS)
        if action == "note":
            command.add_argument("kind", help="e.g. help, correction, relay, followup. Text on stdin")
        if action == "late":
            command.add_argument("target", type=Path)
            command.add_argument("--book", type=int, default=2)
    args = parser.parse_args()
    run = args.run
    try:
        if args.action == "prepare":
            prepare(run)
        if args.action == "take":
            take(run, args.page, sys.stdin.read(), args.call)
        if args.action == "note":
            return note(run, args.kind, sys.stdin.read())
        if args.action == "late":
            return late(run, args.target, args.book)
        print(show(run))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
