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


class FirstSitting(unittest.TestCase):
    def test_evidence(self):
        raw = SITTING / "raw"
        sessions = list(flight.sessions(raw))
        self.assertEqual(len(sessions),8)
        logged = rows(raw / "times.csv")
        expected = [(r["seat"],stage) for r,cards,_,_ in sessions for stage in cards]
        self.assertEqual(len(expected),56)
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
            for view in ("first","full"):
                for doc in (copy/view).glob("*.md"):
                    self.assertEqual(doc.read_bytes(),(SITTING/view/doc.name).read_bytes())
                def keys(path):
                    return {(r["seat"],r["stage"]) for r in rows(path/"marks.csv")}
                self.assertEqual(keys(copy/view),keys(SITTING/view))
        self.assertTrue(all(not r["support"] for r in rows(SITTING/"first/marks.csv")))
        self.assertTrue(all(r["support"] in ("S","I","X","O") for r in rows(SITTING/"full/marks.csv")))

    def test_visits(self):
        folder = SITTING/"visits"
        recorded = rows(folder/"record.csv")
        self.assertEqual([r["document"] for r in recorded],
                         ["plan.md","04-1.md","06-1.md","08-1.md","04-2.md","06-2.md"])
        for entry in recorded:
            self.assertEqual(flight.digest(folder/entry["document"]),entry["sha256"])


if __name__ == "__main__":
    unittest.main()
