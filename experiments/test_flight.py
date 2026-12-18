"""Exercise the desk using temporary fixtures only. No reader responses."""
import contextlib
import io
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "reports/flight"))
import flight
import play
import tie
sys.path.pop(0)


class Desk(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.desk = Path(folder.name)/"run"
        self.out = Path(folder.name)/"keep"
        flight.prepare(self.desk, 20261218)

    def test_routes(self):
        rows = list(flight.sessions(self.desk))
        self.assertEqual(len(rows),8)
        self.assertEqual(len({r["sha256"] for r, *_ in rows}),4)
        for half in (rows[:4],rows[4:]):
            for x,y in (("model","topic"), ("model","order"), ("topic","order")):
                self.assertEqual(len({(r[x],r[y]) for r,*_ in half}),4)
        self.assertEqual(len({(r["model"],r["topic"],r["order"]) for r,*_ in rows}),8)
        for row, cards, replies, missing in rows:
            self.assertEqual(list(cards)[0],row["order"].split("-")[0])
            self.assertEqual(set(list(cards)[:2]),{"meeting","offer"})
            self.assertEqual(list(cards)[2:],["tool","transfer","wait","twists","return"])
            self.assertFalse(replies)
            self.assertEqual(missing,list(cards))
            text = play.deal(self.desk,row["seat"])
            for later in list(cards.values())[1:]:
                self.assertNotIn(later,text)
            self.assertNotIn("remainder of the repository",text)
            self.assertNotIn(row["model"],text)
        with self.assertRaises(FileExistsError):
            flight.prepare(self.desk,42)

    def test_tie_routes(self):
        tie.prepare(self.out)
        rows = list(flight.sessions(self.out))
        self.assertEqual(len(rows),8)
        self.assertEqual(len({r["sha256"] for r,*_ in rows}),4)
        for row,cards,answers,missing in rows:
            names = list(cards)
            self.assertEqual(names[:2],[row["topic"], next(k for k in tie.OPEN if k != row["topic"])])
            self.assertEqual(names[2],"lesson")
            self.assertEqual(names[3],row["order"])
            self.assertEqual(set(names[3:5]),set(tie.CHANGE))
            self.assertEqual(names[5:],["receipt","tags","exit"])
            self.assertEqual(missing,names)
            self.assertFalse(answers)
            opening = play.deal(self.out,row["seat"])
            self.assertIn("Every finite",opening)
            self.assertNotIn("first head",opening)
            self.assertNotIn("pennies",opening)
            self.assertNotIn(cards[names[1]],opening)

    def test_order(self):
        row, cards, _, _ = next(flight.sessions(self.desk))
        first, second, *_ = cards
        n = row["seat"]
        for name, answer in [(second,"X"),(first," \n")]:
            with self.assertRaises(ValueError):
                play.deal(self.desk,n,name,answer)
        text = play.deal(self.desk,n,first,"fixture\n")
        self.assertEqual(text, play.deal(self.desk,n))
        self.assertIn(cards[second],text)
        with self.assertRaises(ValueError):
            play.deal(self.desk,n,first,"rewrite")
        with self.assertRaises(ValueError):
            flight.archive(self.desk,self.out)
        self.assertFalse(self.out.exists())
        (self.desk/n/"return.md").write_text("skipped")
        with self.assertRaises(ValueError):
            list(flight.sessions(self.desk))

    def test_tampering(self):
        for name in ("roster.csv","play.py","01/cards.json"):
            path = self.desk/name
            original = path.read_bytes()
            path.write_bytes(original+b" ")
            with self.assertRaises(ValueError):
                list(flight.sessions(self.desk))
            path.write_bytes(original)

    def test_archive(self):
        for row, cards, _, _ in flight.sessions(self.desk):
            for stage in cards:
                result = play.deal(self.desk,row["seat"],stage,"fixture-"+stage+"\n")
            self.assertIn("DONE",result)
            with self.assertRaises(ValueError):
                play.deal(self.desk,row["seat"],"return","rewrite")
        flight.archive(self.desk,self.out)
        with contextlib.redirect_stdout(io.StringIO()) as capture:
            flight.status(self.out/"raw")
        self.assertIn("8 complete",capture.getvalue())
        for row, cards, _, _ in flight.sessions(self.desk):
            seat = row["seat"]
            first = (self.out/"first"/(seat+".md")).read_text()
            full = (self.out/"full"/(seat+".md")).read_text()
            self.assertEqual(first.count("fixture-"),1)
            self.assertIn("fixture-"+next(iter(cards)),first)
            self.assertEqual(full.count("fixture-"),7)
            self.assertNotIn(row["model"],full)
            self.assertEqual((self.out/"raw"/seat/"return.md").read_text(),"fixture-return\n")
        self.assertEqual(len((self.out/"raw/times.csv").read_text().splitlines()),57)
        with self.assertRaises(FileExistsError):
            flight.archive(self.desk,self.out)
