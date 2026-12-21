"""Rehearsal with invented replies. No student accounts or model calls."""
from datetime import datetime
from itertools import product
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

import hints
import old_reviews
import return_entry as entry
import which_square as sq

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from onboarding.detective import desk
from reports.hints import play, reader
sys.path.pop(0)


class Desk(unittest.TestCase):
    def setUp(self):
        work = TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.run = Path(work.name) / "run"
        desk.prepare(self.run)

    def test_turns_and_custody(self):
        run = self.run
        self.assertEqual({p.name for p in (run / "reader").iterdir()}, {"rules.md", "reader.py"})
        opening = desk.show(run)
        self.assertIn("Opening at 263 = 0", opening)
        self.assertNotIn("Last mark", opening)
        with self.assertRaises(ValueError):
            desk.take(run, "1-last", "too soon", "?")
        with self.assertRaises(FileExistsError):
            desk.prepare(run)
        self.assertEqual(desk.show(run), opening)
        desk.take(run, "1-early", "tentative", "guess-R")
        self.assertIn("Last mark at 1321 = 0", desk.show(run))
        self.assertNotIn("Solution", desk.show(run))
        desk.take(run, "1-last", "I pass.", "pass")
        self.assertIn("Solution R.", desk.show(run))
        self.assertNotIn("Book 2", desk.show(run))
        self.assertEqual(play.sealed(run / "books")[2], "R")
        desk.note(run, "help", "Example supplied.")
        desk.note(run, "correction", "After help.")
        self.assertEqual(desk.load(run / "note-0001.json")["before"], "review")
        self.assertEqual(desk.load(desk.entry(run, "1-last"))["note"], "I pass.")
        review = "I kept one thing.\nClosing mark zero.\n"
        desk.take(run, "review", review)
        with self.assertRaises(ValueError):
            desk.take(run, "review", "replaced")
        self.assertIn("Book 2. Opening at 263 = 0", desk.show(run))
        self.assertNotIn("tentative", desk.show(run))
        self.assertNotIn("Solution T", desk.show(run))
        desk.take(run, "2-early", "?", "?")
        self.assertIn("Last mark at 1321 = 1", desk.show(run))
        late = run.parent / "late"
        with self.assertRaises(ValueError):
            desk.late(run, late)
        desk.take(run, "2-last", "T", "T")
        self.assertIn("Solution T.", desk.show(run))
        self.assertNotIn("closing mark of book one", desk.show(run))
        desk.late(run, late)
        self.assertEqual({p.name for p in late.iterdir()},
                         {"rules.md", "reader.py", "review.txt", "question.md"})
        self.assertEqual((late / "review.txt").read_text(), review)
        page = (late / "question.md").read_text()
        self.assertIn("Book 2. Opening at 263 = 0. Last mark at 1321 = 1.", page)
        for hidden in ("Solution", "tentative", "I pass.", "guess-R", "After help."):
            self.assertNotIn(hidden, page)
        self.assertIn("correct guess", play.show(run / "books", audit=True))

    def test_ask_before_testing(self):
        run = self.run
        for step in ("1-early", "1-last", "review", "2-early", "2-last", "solution", "ending", "skip"):
            desk.take(run, step, "pass", "pass" if step in desk.CALLS else None)
        paper = desk.show(run)
        for snippet in ("## Exchange the two rows", "## Can I change", "1321 | 884 | 81", "263 | 108 | 15"):
            self.assertIn(snippet, paper)
        for later in ("## What can we forget", "https://", "Two old comparisons"):
            self.assertNotIn(later, paper)
        for step in ("curve", "change", "challenge"):
            desk.take(run, step, "a reply")
        with self.assertRaises(ValueError):
            desk.take(run, "test", "too early")
        self.assertIn("Host only", desk.show(run))
        desk.take(run, "prediction", "My exact claim.")
        self.assertIn("My exact claim.", desk.show(run))
        desk.take(run, "test", "an objection")
        desk.take(run, "next", "one more book")
        stamps = [datetime.fromisoformat(desk.load(desk.entry(run, k))["utc"]) for k in desk.questions()]
        self.assertEqual(stamps, sorted(stamps))
        self.assertIsNone(desk.current(run)[0])
        play.extend(run / "books", "R")
        self.assertIn("Book 3. Opening at 263 = 1", play.show(run / "books"))
        desk.late(run, run.parent / "late")
        skipped = run.parent / "skipped"
        with self.assertRaises(ValueError):
            desk.late(run, skipped, 3)
        for stage in ("early", "last"):
            play.show(run / "books", (3, stage, "pass", "private"))
        desk.late(run, skipped, 3)
        page = (skipped / "question.md").read_text()
        self.assertIn("Book 3. Opening at 263 = 1. Last mark at 1321 = 1.", page)
        self.assertNotIn("Book 2", page)
        self.assertNotIn("private", page)


class Answers(unittest.TestCase):
    def test_two_editions_from_the_reader_alone(self):
        # Only signs printed before the second solution. Drop one column at a time.
        records = {}
        for w, first, second in product(range(16), "RT", "RT"):
            x, y, z = map(reader.marks, reader.visits(w, first + second))
            records[w, first + second] = (x[3], y[2], first, y[3], z[2])
        self.assertEqual(len(records), 64)
        given = (0, 0, "R", 0, 1)

        def keep(*indices):
            return {k for k, v in records.items() if all(v[j] == given[j] for j in indices)}

        full = {(w, "RT") for w in (0, 3, 9, 10)}
        self.assertEqual(keep(0, 1, 2, 3, 4), full)
        self.assertEqual(keep(0, 1, 3, 4), full)
        self.assertEqual(keep(0, 2, 3, 4), full | {(w, "RR") for w in (5, 6, 12, 15)})
        self.assertEqual({word[1] for _, word in keep(0, 1, 2, 3)}, set("RT"))
        self.assertEqual({word[1] for _, word in keep(3, 4)}, set("RT"))
        self.assertEqual({word[1] for _, word in keep(1, 4)}, {"T"})
        for (_, word), (_, r, _, _, last) in records.items():
            self.assertEqual(r != last, word[1] == "T")

    def test_skip_the_middle_book(self):
        # Every first history can reach every pair of third marks.
        # When the pair is fixed, its solution identifies the necessary bit.
        outcomes = {}
        for w, e, f, g in product(range(16), "RT", "RT", "RT"):
            rows = list(map(reader.marks, reader.visits(w, e + f + g)))
            first = rows[0][3], rows[1][2]
            third = rows[2][3], rows[3][2]
            bit = first[0] ^ first[1] ^ (e == "T")
            self.assertEqual(bit, (w >> 2) & 1)
            self.assertEqual(third[0] ^ third[1] ^ bit, g == "T")
            outcomes.setdefault((w, e), {})[third] = g
            if (w, e + f + g) in ((0, "RTR"), (15, "TRT")):
                self.assertEqual((first, third), ((0, 0), (1, 1)))
        for (w, _), answers in outcomes.items():
            self.assertEqual(len(answers), 4)
            self.assertEqual(answers[0, 0], "T" if w & 4 else "R")

    def test_rivals_back_on_the_curve(self):
        ends = []
        for w, decision in ((0, "R"), (15, "T"), (6, "T"), (5, "T")):
            start = hints.START[w]
            middle, end = hints.crossing(start, decision)
            self.assertEqual(tuple(map(entry.project, (start, middle, end))), (entry.B, entry.A, entry.B))
            self.assertEqual((sq.mark(middle, 263), sq.mark(end, 1321)), (0, 0))
            self.assertEqual(sq.mark(hints.STEP(end, "R"), 263), int(decision == "T"))
            ends.append(end)
        self.assertEqual(ends[:2], [sq.X, sq.neg(sq.X)])
        self.assertNotEqual(ends[0], ends[1])
        self.assertEqual(old_reviews.reviews(0), (0, 0))
        self.assertEqual(old_reviews.reviews(6), (0, 1))
        self.assertEqual(old_reviews.reviews(5), (1, 0))
        for w, decision in product(range(16), "RT"):
            s, r = old_reviews.book(w, decision)
            a, b = old_reviews.reviews(w)
            self.assertEqual(s ^ r ^ a ^ b, decision == "T")
