"""Replay the critics' dated claims. No model calls or private files."""
import csv
from datetime import datetime
from hashlib import sha256
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import sys

import reprint

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from onboarding.detective import desk
sys.path.pop(0)
REPORTS = ROOT / "reports"


class ThirdPrinting(unittest.TestCase):
    def test_edition(self):
        note = REPORTS / "third-printing/the-third-printing.md"
        self.assertEqual(sha256(note.read_bytes()).hexdigest(),
                         "f9159c945ae21dd98f1983c11dadf71788e0fe05487d5dd7b5bd251fd09679a6")
        lines = note.read_text().splitlines()
        with TemporaryDirectory() as tmp:
            packet = Path(tmp)/"cedar"
            desk.late(REPORTS/"sol-18/desk", packet)
            self.assertEqual((packet/"review.txt").read_text(), lines[18][2:]+"\n")
            self.assertEqual((packet/"question.md").read_text(),
                             "".join(line[2:]+"\n" for line in lines[10:15]))
            for name in ("reader.py", "rules.md"):
                self.assertEqual((packet/name).read_bytes(), (REPORTS/"hints"/name).read_bytes())

    def test_public_replies(self):
        folder = REPORTS/"sol-22"
        with (folder/"times.csv").open() as f:
            rows = list(csv.DictReader(f))
        self.assertEqual([(r["seat"], r["page"]) for r in rows],
                         list(product(("return", "slope", "turn"), ("page", "first", "answer", "test"))))
        for seat in ("return", "slope", "turn"):
            last = None
            for row in rows:
                if seat != row["seat"]:
                    continue
                content = (folder/seat/(row["page"]+".md")).read_bytes()
                self.assertEqual(sha256(content).hexdigest(), row["sha256"])
                stamp = datetime.fromisoformat(row["modified_utc"])
                self.assertTrue(last is None or last < stamp)
                last = stamp

    def test_reviews(self):
        seen, future = reprint.histories()
        self.assertEqual(seen["Cedar"], {(w, "RT") for w in (0, 3, 9, 10)})
        self.assertEqual(seen["Alder"], seen["Cedar"])
        self.assertEqual(seen["Birch"], seen["Alder"] | {(w, "RR") for w in (5, 6, 12, 15)})
        self.assertEqual(len(seen["No review"]), 16)
        self.assertEqual({w for _, w in seen["No review"]}, {"RR", "RT", "TR", "TT"})
        self.assertEqual(reprint.audit(future), {"keeps first open": 15, "also solves second": 6,
                                                "also solves third": 0})

    def test_the_critic_and_the_opening(self):
        for w, e in product(range(16), "RT"):
            first, second = reprint.books(w, e+"R")
            s, r = first
            b = r ^ 1
            fake = 2*b + 4*(s ^ b)
            old, next_pair = reprint.books(fake, "TR")
            self.assertEqual(first, old)
            self.assertEqual(next_pair[0] != second[0], e == "R")
            self.assertEqual(reprint.books(w ^ 6, "T" if e == "R" else "R"), [first])

    def test_a_close_does_not_cross_the_gap(self):
        # For any rival chosen by privacy. Allow zero extra stays or three.
        for w, v, extra in product(range(16), range(16), (0, 3)):
            if reprint.books(w, "R") != reprint.books(v, "T"):
                continue
            left = reprint.books(w, "RR"+"R"*extra+"RR")
            right = reprint.books(v, "TR"+"R"*extra+"TT")
            self.assertEqual(left[1][1], right[1][1])
            self.assertEqual(left[-1], right[-1])
            self.assertNotEqual(left[1][0], right[1][0])
        # Kit's mixed packet. Identical first history, different third returns.
        a, b = (reprint.books(0, word) for word in ("RRR", "RTT"))
        self.assertEqual((a[1][0], a[2][1]), (b[1][0], b[2][1]))
