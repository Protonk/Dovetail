"""Prepare, check and preserve one small Dovetail reading. Adapted from Swirl a480d95."""

import argparse
import csv
from datetime import datetime, timezone
import hashlib
from itertools import product
import json
from pathlib import Path
import random
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MODELS = ("gpt-6.2-sol", "gpt-6-luna")
TOPICS = ("zero", "companions")
ORDERS = ("meeting-first", "offer-first")


def sections(topic, names):
    _, *blocks = (ROOT / "onboarding" / (topic+".md")).read_text().split("\n## ")
    cards = {}
    for block in blocks:
        name, body = block.split("\n", 1)
        cards[name.lower()] = body.strip()
    if tuple(cards) != names or len(blocks) != len(names) or not all(cards.values()):
        raise ValueError("Check the card boundaries in "+topic)
    return cards


def packet(topic, order):
    meeting, _ = (ROOT / "onboarding/README.md").read_text().split("<!-- end of opening -->")
    room = sections(topic, ("offer", "tool", "transfer"))
    first = {"meeting": meeting.strip(), "offer": room.pop("offer")}
    if order == "offer-first":
        first = dict(reversed(list(first.items())))
    return {**first, **room, **sections("delay", ("wait", "twists", "return"))}


def roster(seed, topics=TOPICS, orders=ORDERS):
    # Each half contains every pair of factor levels, even if we pause at four.
    rng = random.Random(seed)
    seats = []
    for half in rng.sample([0, 1], 2):
        block = [(MODELS[i], topics[j], orders[(i+j+half)%2])
                 for i,j in product(range(2), repeat=2)]
        rng.shuffle(block)
        seats.extend(block)
    return [(f"{i:02}", *row) for i, row in enumerate(seats, 1)]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def prepare(path, seed, *, seats=None, make_packet=packet):
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    seats = roster(seed) if seats is None else seats
    packets = [(row, make_packet(*row[2:])) for row in seats]
    path.mkdir(parents=True, exist_ok=False)
    shutil.copyfile(HERE / "play.py", path / "play.py")
    with (path / "roster.csv").open("x", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["seat", "model", "topic", "order", "sha256"])
        for row, cards in packets:
            seat = path / row[0]
            seat.mkdir()
            file = seat / "cards.json"
            file.write_text(json.dumps(cards, ensure_ascii=False, indent=2)+"\n")
            writer.writerow([*row, digest(file)])
    plan = dict(source=revision, seed=seed, prepared=datetime.now(timezone.utc).isoformat(),
                roster=digest(path/"roster.csv"), player=digest(path/"play.py"))
    (path / "plan.json").write_text(json.dumps(plan, indent=2)+"\n")
    (path / "log.md").write_text("# Facilitator log\n")


def sessions(path):
    plan = json.loads((path / "plan.json").read_text())
    if digest(path/"roster.csv") != plan["roster"] or digest(path/"play.py") != plan["player"]:
        raise ValueError("Changed roster or player")
    with (path / "roster.csv").open() as stream:
        rows = list(csv.DictReader(stream))
    if [row["seat"] for row in rows] != [row[0] for row in roster(plan["seed"])]:
        raise ValueError("Missing or reordered seats")
    for row in rows:
        seat = path / row["seat"]
        file = seat / "cards.json"
        if digest(file) != row["sha256"]:
            raise ValueError(seat.name+" has changed cards")
        cards = json.loads(file.read_text())
        replies = {}
        missing = []
        if {f.stem for f in seat.glob("*.md")} - set(cards):
            raise ValueError(seat.name+" has unexpected replies")
        for stage in cards:
            answer = seat / (stage+".md")
            if not answer.exists():
                missing.append(stage)
            elif missing or not answer.read_text().strip():
                raise ValueError(f"Unexpected or empty reply at {seat.name} {stage}")
            else:
                replies[stage] = answer
        yield row, cards, replies, missing


def status(path):
    done = 0
    for row, cards, replies, missing in sessions(path):
        print(row["seat"], row["model"], row["topic"], row["order"],
              f"{len(replies)}/{len(cards)}", missing[0] if missing else "done")
        done += not missing
    print(f"{done} complete")


def archive(path, out):
    rows = list(sessions(path))
    unfinished = [row["seat"] for row, _, _, missing in rows if missing]
    if unfinished:
        raise ValueError("Missing answers at " + ", ".join(unfinished))
    if path.resolve() in out.resolve().parents:
        raise ValueError("Keep the archive outside the desk")
    out.mkdir(parents=True, exist_ok=False)
    raw = out / "raw"
    raw.mkdir()
    for name in ("roster.csv", "plan.json", "play.py", "log.md"):
        shutil.copy2(path/name, raw/name)
    for group in ("first", "full"):
        (out/group).mkdir()
    with (raw/"times.csv").open("x") as dates, (out/"first/marks.csv").open("x") as first, \
            (out/"full/marks.csv").open("x") as full:
        times, cold, review = [csv.writer(f, lineterminator="\n") for f in (dates,first,full)]
        times.writerow(["seat","stage","modified_utc","sha256"])
        for sheet in (cold,review):
            sheet.writerow(["seat","stage","verdict","support","evidence","snag_or_question"])
        for row, cards, replies, _ in rows:
            seat = row["seat"]
            (raw/seat).mkdir()
            shutil.copy2(path/seat/"cards.json",raw/seat)
            body = []
            for stage, answer in replies.items():
                shutil.copy2(answer, raw/seat)
                stamp = datetime.fromtimestamp(answer.stat().st_mtime, timezone.utc)
                times.writerow([seat, stage, stamp.isoformat(), digest(answer)])
                body.extend(["## "+stage, cards[stage], "### Reply", answer.read_text()])
                review.writerow([seat,stage,"","","",""])
                if stage == next(iter(cards)):
                    cold.writerow([seat,stage,"","","",""])
                    (out/"first"/(seat+".md")).write_text("\n\n".join(body))
            (out/"full"/(seat+".md")).write_text("\n\n".join(body))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="action", required=True)
    prep = subs.add_parser("prepare")
    prep.add_argument("path", type=Path)
    prep.add_argument("--seed", type=int, default=20261218)
    subs.add_parser("status").add_argument("path", type=Path)
    collect = subs.add_parser("archive")
    collect.add_argument("path", type=Path)
    collect.add_argument("out", type=Path)
    args = parser.parse_args()
    try:
        if args.action == "prepare":
            prepare(args.path, args.seed)
        elif args.action == "status":
            status(args.path)
        else:
            archive(args.path, args.out)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
