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
        flight.prepare(self.desk)

    def test_current(self):
        [(row,cards,replies,missing)] = flight.sessions(self.desk)
        self.assertEqual(list(cards), ["tuesday","thursday","friday","curves","every"])
        first = play.deal(self.desk,"01")
        self.assertIn("Monday", first)
        self.assertNotIn("Friday",first)
        self.assertNotIn("389a1",first)
        self.assertFalse(replies)
        self.assertEqual(list(cards),missing)
        self.assertNotRegex(str(cards).lower(),r"\b(coins?|random|toss(es)?|probability)\b")
        with self.assertRaises(FileExistsError):
            flight.prepare(self.desk)
        with self.assertRaises(ValueError):
            flight.prepare(self.out, 0)

    def test_unsigned(self):
        many = self.desk.parent / "returns"
        flight.prepare(many, 2, unsigned=True)
        a, b = list(flight.sessions(many))
        self.assertEqual(a[1], b[1])
        self.assertEqual(tuple(a[1]), flight.STAGES + flight.EXTRA)
        for stage, text in flight.packet().items():
            self.assertEqual(a[1][stage], text)
        with self.assertRaises(ValueError):
            flight.prepare(self.out, unsigned=True, replay="01")
        for row, cards, _, _ in (a, b):
            seat = row["seat"]
            for stage, text in cards.items():
                page = play.deal(many, seat)
                self.assertIn(text, page)
                if stage in ("slip", "later"):
                    self.assertNotIn("53771", page)
                if stage == "slip":
                    self.assertNotIn("210", page)
                if stage == "balance":
                    self.assertNotIn("witness", page)
                if stage == "morning":
                    self.assertIn(r"A\ge16K", page)
                    self.assertNotIn(r"B\ge16K", page)
                    with self.assertRaises(ValueError):
                        play.deal(many, seat, "evening", "too early")
                if stage == "evening":
                    self.assertIn(r"B\ge16K", page)
                    self.assertTrue((many/seat/"morning.md").is_file())
                if stage == "meter":
                    self.assertIn("|C'|", page)
                    self.assertNotIn(r"\frac{A}", page)
                if stage == "again":
                    self.assertIn(r"\frac{A}", page)
                self.assertNotIn("withhold that signature", page)
                play.deal(many, seat, stage, "fixture-"+stage+"\n")
        flight.archive(many, self.out)
        self.assertNotIn("fixture-slip", (self.out/"first/01.md").read_text())
        self.assertIn("fixture-balance", (self.out/"full/02.md").read_text())
        self.assertEqual((self.out/"raw/01/slip.md").read_text(), "fixture-slip\n")

    def test_routes(self):
        flight.prepare(self.out,replay="01")
        self.compare_saved("01")
        rows = list(flight.sessions(self.out))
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
            text = play.deal(self.out,row["seat"])
            for later in list(cards.values())[1:]:
                self.assertNotIn(later,text)
            self.assertNotIn("remainder of the repository",text)
            self.assertNotIn(row["model"],text)

    def test_original_unsigned(self):
        flight.prepare(self.out, replay="unsigned")
        saved = flight.HERE.parent/"sol-unsigned-01/raw"
        for name in ("roster.csv", "play.py", "01/cards.json", "02/cards.json"):
            self.assertEqual((self.out/name).read_bytes(), (saved/name).read_bytes())
        current = {**flight.packet(), **flight.packet(flight.RETURNS, flight.EXTRA)}
        for _, cards, replies, missing in flight.sessions(self.out):
            self.assertEqual(list(cards), list(current)[:10])
            self.assertEqual([s for s in cards if cards[s] != current[s]],
                             ["thursday", "every", "paths", "heights", "balance"])
            self.assertFalse(replies)
            self.assertEqual(missing, list(cards))

    def test_witness_replay(self):
        flight.prepare(self.out, replay="witness")
        saved = flight.HERE.parent/"sol-unsigned-02/raw"
        for name in ("roster.csv", "play.py", "01/cards.json", "02/cards.json"):
            self.assertEqual((self.out/name).read_bytes(), (saved/name).read_bytes())
        for _, cards, replies, missing in flight.sessions(self.out):
            self.assertEqual(tuple(cards), flight.STAGES+flight.EXTRA)
            self.assertEqual(list(cards)[-5:], ["balance", "morning", "evening", "meter", "again"])
            self.assertNotIn("withhold that signature", str(cards))
            self.assertFalse(replies)
            self.assertEqual(missing, list(cards))

    def compare_saved(self, number):
        raw = flight.HERE.parent/("sol-luna-"+number)/"raw"
        for name in ("roster.csv","play.py",*(f"{n:02}/cards.json" for n in range(1,9))):
            self.assertEqual((self.out/name).read_bytes(),(raw/name).read_bytes())

    def test_tie_routes(self):
        tie.prepare(self.out)
        self.compare_saved("02")
        rows = list(flight.sessions(self.out))
        self.assertEqual(len(rows),8)
        self.assertEqual(len({r["sha256"] for r,*_ in rows}),4)
        for row,cards,answers,missing in rows:
            names = list(cards)
            self.assertEqual(names[:2],[row["topic"], next(k for k in ("tie","strict") if k != row["topic"])])
            self.assertEqual(names[2],"lesson")
            self.assertEqual(names[3],row["order"])
            self.assertEqual(set(names[3:5]),set(("price","stop")))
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
        (self.desk/n/"every.md").write_text("skipped")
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
        many = self.desk.parent/"paired"
        flight.prepare(many,2)
        self.assertEqual(len(list(flight.sessions(many))),2)
        for row, cards, _, _ in flight.sessions(many):
            for stage in cards:
                result = play.deal(many,row["seat"],stage,"fixture-"+stage+"\n")
            self.assertIn("DONE",result)
            with self.assertRaises(ValueError):
                play.deal(many,row["seat"],"every","rewrite")
        flight.archive(many,self.out)
        with contextlib.redirect_stdout(io.StringIO()) as capture:
            flight.status(self.out/"raw")
        self.assertIn("2 complete",capture.getvalue())
        for row, cards, _, _ in flight.sessions(many):
            seat = row["seat"]
            first = (self.out/"first"/(seat+".md")).read_text()
            full = (self.out/"full"/(seat+".md")).read_text()
            self.assertEqual(first.count("fixture-"),1)
            self.assertIn("fixture-"+next(iter(cards)),first)
            self.assertEqual(full.count("fixture-"),5)
            self.assertNotIn("sha256",full)
            self.assertEqual((self.out/"raw"/seat/"every.md").read_text(),"fixture-every\n")
        self.assertEqual(len((self.out/"raw/times.csv").read_text().splitlines()),11)
        with self.assertRaises(FileExistsError):
            flight.archive(many,self.out)
        (self.out/"raw/01/every.md").write_text("different reply")
        with self.assertRaisesRegex(ValueError,"Changed saved reply"):
            flight.archive(self.out/"raw",self.out.parent/"changed")
