"""Prepare, check and preserve one small Dovetail reading. Adapted from Swirl a480d95."""

import argparse
import csv
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CARDS = ROOT / "onboarding/cards.md"
STAGES = ("tuesday", "thursday", "friday", "curves", "every")
RETURNS = ROOT / "onboarding/unsigned.md"
EXTRA = ("slip", "later", "paths", "heights", "balance", "morning", "evening", "meter", "again")
REPLAYS = {"01": "sol-luna-01", "02": "sol-luna-02",
           "unsigned": "sol-unsigned-01", "witness": "sol-unsigned-02"}


def packet(path=CARDS, stages=STAGES):
    _, *blocks = path.read_text().split("\n## ")
    cards = {}
    for block in blocks:
        name, body = block.split("\n", 1)
        cards[name.lower()] = body.strip()
    if tuple(cards) != stages or len(blocks) != len(cards) or not all(cards.values()):
        raise ValueError("Check the card boundaries in "+str(path))
    return cards


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def prepare(path, seats=1, *, replay=None, unsigned=False):
    if replay is None:
        if seats < 1:
            raise ValueError("Give at least one seat")
        cards = packet()
        source = {"cards": digest(CARDS), "desk": digest(Path(__file__))}
        if unsigned:
            cards.update(packet(RETURNS, EXTRA))
            source["unsigned"] = digest(RETURNS)
        topic = "unsigned" if unsigned else "finality"
        packets = [((f"{i:02}", "", topic, "dated"), cards) for i in range(1,seats+1)]
        player = HERE / "play.py"
    else:
        if replay not in REPLAYS or seats != 1 or unsigned:
            raise ValueError("A replay keeps the recorded roster")
        raw = HERE.parent / REPLAYS[replay] / "raw"
        packets = [(tuple(row[k] for k in ("seat","model","topic","order")), cards)
                   for row,cards,_,_ in sessions(raw)]
        source = {"replay": replay, "plan": digest(raw/"plan.json")}
        player = raw / "play.py"
    path.mkdir(parents=True, exist_ok=False)
    shutil.copyfile(player, path / "play.py")
    with (path / "roster.csv").open("x", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["seat", "model", "topic", "order", "sha256"])
        for row, cards in packets:
            seat = path / row[0]
            seat.mkdir()
            file = seat / "cards.json"
            file.write_text(json.dumps(cards, ensure_ascii=False, indent=2)+"\n")
            writer.writerow([*row, digest(file)])
    plan = dict(source=source, seats=len(packets), prepared=datetime.now(timezone.utc).isoformat(),
                roster=digest(path/"roster.csv"), player=digest(path/"play.py"))
    (path / "plan.json").write_text(json.dumps(plan, indent=2)+"\n")
    (path / "log.md").write_text("# Facilitator log\n")


def sessions(path):
    plan = json.loads((path / "plan.json").read_text())
    if digest(path/"roster.csv") != plan["roster"] or digest(path/"play.py") != plan["player"]:
        raise ValueError("Changed roster or player")
    with (path / "roster.csv").open() as stream:
        rows = list(csv.DictReader(stream))
    # Both historical plans have eight saved seats and no seats field.
    count = plan.get("seats", 8)
    if not rows or [row["seat"] for row in rows] != [f"{i:02}" for i in range(1,count+1)]:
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
    # Rebuilding a saved sitting must not substitute checkout times for answer dates.
    dates_file = path / "times.csv"
    saved = {}
    if dates_file.exists():
        with dates_file.open(newline="") as stream:
            entries = list(csv.DictReader(stream))
        keys = [(row["seat"],stage) for row,cards,_,_ in rows for stage in cards]
        if [(r["seat"],r["stage"]) for r in entries] != keys:
            raise ValueError("Changed dates or answer order")
        for (seat,stage), item in zip(keys,entries):
            if digest(path/seat/(stage+".md")) != item["sha256"]:
                raise ValueError("Changed saved reply")
            saved[seat,stage] = datetime.fromisoformat(item["modified_utc"])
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
                stamp = saved.get((seat,stage)) or datetime.fromtimestamp(answer.stat().st_mtime, timezone.utc)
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
    prep.add_argument("--unsigned", action="store_true", help="follow the five cards with the return exercise")
    choice = prep.add_mutually_exclusive_group()
    choice.add_argument("--seats", type=int, default=1)
    choice.add_argument("--replay", choices=tuple(REPLAYS), help="use a historical packet and roster")
    subs.add_parser("status").add_argument("path", type=Path)
    collect = subs.add_parser("archive")
    collect.add_argument("path", type=Path)
    collect.add_argument("out", type=Path)
    args = parser.parse_args()
    try:
        if args.action == "prepare":
            prepare(args.path, args.seats, replay=args.replay, unsigned=args.unsigned)
        elif args.action == "status":
            status(args.path)
        else:
            archive(args.path, args.out)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
