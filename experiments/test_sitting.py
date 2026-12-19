"""Rebuild the two reading views from the dated public record. No model calls."""
import csv
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

REPORTS = Path(__file__).resolve().parents[1] / "reports"
SITTING = REPORTS / "sol-luna-01"
sys.path.insert(0, str(REPORTS / "flight"))
import flight
sys.path.pop(0)


def rows(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))


class Sitting(unittest.TestCase):
    def test_first(self):
        self.check_archive(SITTING, 56)

    def test_tie(self):
        self.check_archive(REPORTS/"sol-luna-02", 64)

    def test_unsigned(self):
        folder = REPORTS/"sol-unsigned-01"
        self.check_archive(folder, 20, seats=2)
        self.check_visits(folder/"return", [
            "../questions.md", "01-before.md", "02-before.md", "01-test.md", "02-test.md",
            "02-check.md", "01-check.md", "revision.md", "01-revision.md", "02-revision.md",
        ])

    def test_witness(self):
        folder = REPORTS/"sol-unsigned-02"
        self.check_archive(folder, 28, seats=2)
        self.check_visits(folder/"return", [
            "four.md", "01-before.md", "02-before.md", "01-attempt.md", "02-attempt.md",
            "inputs.md", "02-paths.md", "01-paths.md", "01-last.md", "02-last.md",
        ])

    def check_archive(self, folder, total, seats=8):
        raw = folder / "raw"
        sessions = list(flight.sessions(raw))
        self.assertEqual(len(sessions), seats)
        logged = rows(raw / "times.csv")
        expected = [(r["seat"],stage) for r,cards,_,_ in sessions for stage in cards]
        self.assertEqual(len(expected),total)
        self.assertEqual([(r["seat"],r["stage"]) for r in logged],expected)
        prior = {}
        for entry in logged:
            seat = entry["seat"]
            reply = raw / seat / (entry["stage"]+".md")
            self.assertEqual(flight.digest(reply),entry["sha256"])
            stamp = datetime.fromisoformat(entry["modified_utc"])
            self.assertLessEqual(prior.get(seat,stamp),stamp)
            prior[seat] = stamp
        self.assertNotEqual(sha256(reply.read_bytes()+b" ").hexdigest(),entry["sha256"])

        with TemporaryDirectory() as tmp:
            copy = Path(tmp) / "review"
            flight.archive(raw,copy)
            self.assertEqual((copy/"raw/times.csv").read_bytes(),(raw/"times.csv").read_bytes())
            for view in ("first","full"):
                for doc in (copy/view).glob("*.md"):
                    self.assertEqual(doc.read_bytes(),(folder/view/doc.name).read_bytes())
                def keys(path):
                    return {(r["seat"],r["stage"]) for r in rows(path/"marks.csv")}
                self.assertEqual(keys(copy/view),keys(folder/view))
        self.assertTrue(all(not r["support"] for r in rows(folder/"first/marks.csv")))
        self.assertTrue(all(r["support"] in ("S","I","X","O") for r in rows(folder/"full/marks.csv")))

    def test_visits(self):
        self.check_visits(SITTING/"visits",
                          ["plan.md","04-1.md","06-1.md","08-1.md","04-2.md","06-2.md"])

    def test_swapped(self):
        self.check_visits(REPORTS/"sol-luna-02/return",
                          ["card.md", *(f"{i:02}.md" for i in range(1,9)),
                           "check.md","06-check.md"])

    def check_visits(self, folder, expected):
        recorded = rows(folder/"record.csv")
        self.assertEqual([r["document"] for r in recorded],expected)
        dates = [datetime.fromisoformat(r["saved_utc"]) for r in recorded]
        self.assertEqual(dates,sorted(dates))
        for entry in recorded:
            self.assertEqual(flight.digest(folder/entry["document"]),entry["sha256"])


if __name__ == "__main__":
    unittest.main()
