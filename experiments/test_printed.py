"""Check the actual display against its proof and locate each deliberate failure."""
import json
import subprocess
from unittest import TestCase

import printed

# Key the negative controls independently of the generated examples, page order and
# source offsets. Change exactly one occurrence in each named registry expression.
MUTATIONS = [
    ("PrimeChoice.cost", r"2k\le d", r"3k\le d"),
    # when-may-i-stop
    ("Stop.gaps", r"2\cdot55+2", r"2\cdot55+1"),
    ("Stop.splitGap", r"9\cdot55+1", r"9\cdot55+2"),
    ("Stop.copy", r"2x(y-x)", r"2y(y-x)"),
    ("Stop.account", r"(B_t-b)", r"(b-B_t)"),
    # which-ten
    ("Halves.coordinate", r"t=p-q", r"t=p+q"),
    ("Halves.minor", r"il-jk\ne0\land ", r""),
    ("Halves.old", r"3\mid(i-j-k+l)", r"3\mid(i-j+k+l)"),
    ("Halves.difference", r"t=p-(n-1)q", r"t=p-nq"),
    ("Halves.cyclic", r"\gcd(m,n)", r"n"),
    ("SignSlip.parity", r"i+j=2k", r"i+j=k"),
    ("SignSlip.centre", r"h-l+|u|", r"h-l-|u|"),
    ("SignSlip.window", r"\mathcal{R}(c)\iff(1\le 2c", r"\mathcal{R}(c)\iff(1< 2c"),
    ("SignSlip.factor", r"3\mid 16m", r"3\mid 15m"),
    ("MarkFile.centre", r"x=8\lor x=9", r"x=7\lor x=9"),
    ("MarkFile.largest", r"l-x\le m", r"l-x\le m+1"),
    ("CutOrder.cubic", r"2a+4b+8c+16d", r"2a+4b+8c+15d"),
    ("CutOrder.receipts", r"-290+11a-4b+c", r"-290+11a-5b+c"),
    ("CutOrder.late", r"x-83\le e", r"x-84\le e"),
    ("CutOrder.fee", r"-2e\le w\land w\le2e", r"-2e\le w\land w\le e"),
    ("NearSheet.ruler", r"m^2(1-s)=2j^2", r"m^2(1-s)=j^2"),
    ("NearSheet.rank", r"61b=-1332a", r"61b=-1331a"),
    ("NearSheet.drop", r"eB\le1", r"eB\le2"),
    ("NearSheet.localStep", r"(s+t)(d-1)-(v-s)", r"(s+t)(d-1)+(v-s)"),
    ("NearSheet.tail", r"a-x\land a-x\le a", r"a-x\land a-x<a"),
    ("NearSheet.quote", r"3-x\le e)\Rightarrow1", r"3-x\le e)\Rightarrow2"),
    ("NearSheet.mask", r"N+d<2L", r"N+d\le2L"),
    ("AgainTen.path", r"b+j=1", r"b+j=2"),
    ("AgainTen.side", r"(j=k\lor j+k=t)", r"(j=k\lor j-k=t)"),
    ("AgainTen.rate", r"2p=2s+1-s", r"2p=2s+1+s"),
    ("AgainTen.twice", r"20q-12p+1", r"20q-12p-1"),
    ("SeamNames.basis", r"ar-bp=1\Rightarrow", r"ar-bp=2\Rightarrow"),
    ("SeamNames.bounds", r"7u+24v<24", r"7u+24v<25"),
    ("SeamNames.dates", r"i+25\le55", r"i+25\le54"),
    ("SeamNames.witness", r"55\mid16", r"54\mid16"),
    ("ExactNames.nine", r"404262504570", r"404262504571"),
    ("ExactNames.pair", r"2exy", r"3exy"),
    ("ExactNames.gap", r"3\le7e", r"4\le7e"),
    ("ExactNames.errors", r"2t-3s", r"2t-2s"),
    # start-at-the-other-end
    ("Fifth.readings", r"l-2m+r=2x", r"l-2m+r=x"),
    ("Fifth.price", r"2A\le C|b|", r"2A<C|b|"),
    ("Fifth.reprice", r"(2a)(2u)+c(4w)", r"(2a)(2u)+c(2w)"),
    ("Fifth.shared", r"h\ne0\land h^2=k^2", r"h^2=k^2"),
    ("Fifth.shared", r"h^2=k^2\land ", r""),
    ("Fifth.ratio", r"h\ne0\land k\ne0", r"k\ne0"),
    ("Fifth.ratio", r"k\ne0\land ", r""),
    ("Fifth.ratio", r"h^2d\le Ck^2|b|", r"k^2d\le Ch^2|b|"),
    ("Fifth.nearest", r"2u\le a+b", r"2u<a+b"),
    ("GaugeSlip.contrast", r"=56r", r"=56"),
    ("GaugeSlip.signed", r"x=12\lor x=14", r"x=13\lor x=14"),
    ("GaugeSlip.window", r"1\le 2c\land c<1", r"1\le 2c\land c\le1"),
    ("GaugeSlip.precision", r"p+u\le q", r"p+u<q"),
    ("GridLabel.residual", r"6e<1", r"6e\le1"),
    ("GridLabel.transfer", r"2p<19", r"2p<18"),
    ("CutSum.account", r"-5a+11b-4c+d", r"-5a+10b-4c+d"),
    ("CutSum.three", r"a<-c\land b<-c", r"a<c\land b<-c"),
    ("CutSum.frequency", r"0<n-k\land", r"1<n-k\land"),
    ("NearIndex.lead", r"d<h)\land", r"d\le h)\land"),
    ("NearIndex.order", r"A-i^2-(m-i+1)", r"A-i^2-(m-i)"),
    ("NearIndex.rise", r"2(u+v)\le2+u^2", r"2(u+v)\le1+u^2"),
    ("NearIndex.back", r"x-y-2z\le", r"x-y-3z\le"),
    ("NearIndex.crest", r"n^2s=1", r"ns=1"),
    ("NearIndex.errors", r"6(x-z)\le1", r"7(x-z)\le1"),
    ("AgainSignal.outside", r"2(a-b)=12v", r"2(a+b)=12v"),
    ("AgainSignal.touch", r"a+2h=b\land0", r"a+h=b\land0"),
    ("AgainSignal.visit", r"(2n+1)(n+8)", r"(2n+1)(n+7)"),
    ("AgainSignal.repair", r"e<3(1-x^2)", r"e<2(1-x^2)"),
    ("SeamSignal.budget", r"v<qw)\Rightarrow0<t", r"v<qw)\Rightarrow1<t"),
    ("SeamSignal.pitch", r"24e+7d=1", r"24e+7d=2"),
    ("SeamSignal.width", r"0<y\iff e<g", r"0<y\iff e\le g"),
    ("SeamSignal.mass", r"1-h<c)\Rightarrow1", r"1-h<c)\Rightarrow2"),
    ("ExactSignal.arrows", r"xu+yv", r"xu-yv"),
    ("ExactSignal.debit", r"lw\le py", r"lw<py"),
    ("ExactSignal.books", r"2x(y-x)", r"3x(y-x)"),
    ("ExactSignal.ray", r"9+(4+3z)", r"8+(4+3z)"),
    # how-deep
    ("Rulers.determinant", r"16(ac-b^2)", r"4(ac-b^2)"),
    ("Rulers.price", r"0\le B\land ", r""),
    ("Rulers.column", r"=-n(ad-bc)", r"=n(ad-bc)"),
    ("Rulers.receipt", r"1082768", r"1088639"),
    ("Rulers.shear", r"(b+na)^2", r"(b-na)^2"),
    ("OrderSlip.crossing", r"\iff 256\le c", r"\iff 255\le c"),
    ("OrderSlip.window", r"2\le 3c\land c<1", r"2\le 3c\land c\le1"),
    ("OrderSlip.opening", r"468\le x-16", r"469\le x-16"),
    ("OrderSlip.marks", r"9\le17-y", r"10\le17-y"),
    ("OrderSlip.factors", r"g(h-x^4y^2)", r"g(h-x^2y)"),
    ("MarkBill.classes", r"\mathcal{B}(t,x)", r"\mathcal{B}(x,t)"),
    ("MarkBill.extension", r"u+v+w=d", r"u+v-w=d"),
    ("CutScale.fold", r"27-25s=2", r"27-24s=2"),
    ("CutScale.rates", r"2b-v<1", r"2b-v\le1"),
    ("CutScale.trial", r"15m\le16p", r"16m\le16p"),
    ("CutScale.remainder", r"s(b-a)-(v-sa)", r"s(b-a)+(v-sa)"),
    ("CutScale.peak", r"y-x\le2e", r"y-x\le e"),
    ("NearScale.slope", r"2(m-2j^2)a", r"2(m-j^2)a"),
    ("NearScale.fourth", r"4j^3", r"3j^3"),
    ("NearScale.date", r"11500000r", r"1150000r"),
    ("NearScale.peak", r"2(x-y)(x+y)", r"2(x-y)(x-y)"),
    ("NearScale.scale", r"12(u-(p-1))", r"13(u-(p-1))"),
    ("NearScale.retreat", r"\mathcal{C}(64,3,9)", r"\mathcal{C}(64,13,9)"),
    ("AgainDesk.previous", r"d+1=m", r"d+2=m"),
    ("AgainDesk.first", r"c=1\land d=41", r"c=1\land d=40"),
    ("AgainDesk.blind", r"2u+v=1\land u+2v", r"2u+v=1\land u+3v"),
    ("AgainDesk.pooled", r"3(b+y)=2", r"3(b+y)=1"),
    ("SeamGaps.least", r"v=1-g\iff u=0", r"v=1-g\iff u=1"),
    ("SeamGaps.earlier", r"e<e+d-x", r"e<e+d-2x"),
    ("SeamGaps.splitGap", r"(e-d)+d=e", r"(e-d)+d=d"),
    ("SeamGaps.shelf", r"31-(n-24)=55-n", r"31-(n-24)=56-n"),
    ("ExactPrice.desk", r"3l\le 2b", r"3l<2b"),
    ("ExactPrice.index", r"3\cdot45^2", r"2\cdot45^2"),
    ("ExactPrice.turn", r"d-x<b", r"d-x<0"),
    ("ExactPrice.strict", r"x<b \land", r"x\le b \land"),
    ("ExactPrice.clock", r"256e^2", r"250e^2"),
    ("ExactPrice.mixture", r"p\ne q", r"p=q"),
    # lift-the-string
    ("Lantern.slips", r"i-k=-6", r"i-k=6"),
    ("Lantern.correction", r"t(1+t)(p-q)", r"t(1+t)(q-p)"),
    ("Lantern.mirror", r"=t(2a)^2", r"=t(2a)"),
    ("Lantern.rate", r"0<a", r"0\le a"),
    ("Lantern.nine", r"5t\le4", r"5t<4"),
    ("Lantern.witch", r"(1+u^2)v=1", r"(1+u)v=1"),
    ("Lantern.accumulated", r"=(ma)^2", r"=ma^2"),
    ("Lantern.ticket", r"w^2\le 2e+e^2", r"w^2\le 3e+e^2"),
    ("Lantern.string", r"=r(16+r)", r"=r(16-r)"),
    ("Lantern.writeBit", r"3u\le10", r"3u\le15"),
    ("CutSlip.reserve", r"(1-q)-p=w", r"(1-q)-p=2w"),
    ("CutSlip.lastPiece", r"u\le a)", r"u<a)"),
    ("CutSlip.window", r"256c<255", r"256c\le255"),
    ("CutSlip.share", r"w=nu\land 0<u", r"w=nu\land 0\le u"),
    ("CutSlip.marked", r"b-y<a-x", r"b-y\le a-x"),
    ("CutSlip.readShare", r"(n-1)m=(m-1)n", r"(n-1)m=(m+1)n"),
    ("CutSlip.gap", r"14r\le15r+y-x", r"15r\le15r+y-x"),
    ("Diary.pencil", r"1-u-x", r"1+u-x"),
    ("Diary.change", r"x=1-a\land y=1-b", r"x=1-a\land y=b"),
    ("Diary.blocks", r"x=a\land y=(k-1)a+1", r"x=a\land y=(k-1)a+2"),
    ("CutString.difference", r"a(2j-1)+b", r"a(2j+1)+b"),
    ("CutString.balance", r"4c+d=3e+f+g", r"4c+d=3e-f+g"),
    ("CutString.bound", r"11e\le8m", r"11e\le7m"),
    ("NearPins.steps", r"\Rightarrow L=n^2S", r"\Rightarrow L=nS"),
    ("NearPins.strip", r"729\le L", r"730\le L"),
    ("NearPins.rounding", r"n^2u-4q\le4", r"n^2u-4q\le6"),
    ("NearPins.bit", r"16Y=v^2 L", r"4Y=v^2 L"),
    ("NearPins.rehearsal", r"162^2 L", r"16^2 L"),
    ("AgainPins.pins", r"76^2 L<", r"77^2 L<"),
    ("AgainPins.station", r"88-12j=88-12k", r"88-12j=88-11k"),
    ("AgainPins.separate", r"3(2d+1)(d+8)", r"3(2d+1)(d+9)"),
    ("AgainPins.rival", r"76+(88-12k)", r"75+(88-12k)"),
    ("SeamString.meter", r"y<9\iff1-e<x", r"y<9\iff1-e\le x"),
    ("SeamString.lifted", r"512h\le96", r"512h\le97"),
    ("SeamString.visit", r"x+54z=7-d", r"x+54z=7+d"),
    ("SeamString.charge", r"v=55\iff u=24", r"v=55\iff u=25"),
    ("ExactString.root", r"a-bD", r"a+bD"),
    ("ExactString.pins", r"74^2L", r"84^2L"),
    ("ExactString.side", r"x^2=y^2 \land ((x", r"x^2=y^2+1 \land ((x"),
    ("ExactString.diagonal", r"1-2d\le 1-2x", r"1-d\le 1-2x"),
]

# Independent expectations for the manuscripts and the displayed declarations.
# Friday is a table and has a separate control.
MANUSCRIPTS = {
    "which-prime": (1, "PrimeChoice"),
    "when-may-i-stop": (4, "Stop"),
    "which-ten": (34, "Halves SignSlip MarkFile CutOrder NearSheet AgainTen SeamNames ExactNames"),
    "start-at-the-other-end": (33, "Fifth GaugeSlip GridLabel CutSum NearIndex AgainSignal SeamSignal ExactSignal"),
    "how-deep": (37, "Rulers OrderSlip MarkBill CutScale NearScale AgainDesk SeamGaps ExactPrice"),
    "lift-the-string": (40, "Lantern CutSlip Diary CutString NearPins AgainPins SeamString ExactString"),
}
STOP = "when-may-i-stop"


class Manuscripts(TestCase):
    def test_registration(self):
        self.assertEqual(set(printed.PAGES), MANUSCRIPTS.keys())
        for paper, (count, modules) in MANUSCRIPTS.items():
            controls = {name for name, _, _ in MUTATIONS if name.split(".")[0] in modules.split()}
            self.assertEqual(len(controls), count)
            self.assertEqual(controls, printed.PAGES[paper].keys())
            text = printed.read(paper)
            program = printed.client(paper, text)
            if paper == STOP:
                controls.add("Stop.friday")
            uses = [line.split(" := Client.")[-1] for line in program.splitlines()
                    if line.startswith("example :")]
            self.assertCountEqual(uses, controls)
            self.assertIn("set_option autoImplicit false\n", program)
        for bad in ("[a]\nU.t x\n[b]\nU.t y", "[a]\n[a]\n", "U.t x", "[a]\nU.t; x"):
            with self.assertRaises(ValueError):
                printed.registry(bad)

    def test_layout(self):
        # Shift all pages and swap two complete expressions on the same page.
        # Their proof names must follow the expressions.
        text = printed.read(STOP)
        matches = printed.locate(STOP, text)
        first, second = (matches[f"Stop.{n}"].tex for n in ("gaps", "splitGap"))
        swap = text.replace(first, "<<first>>").replace(second, first).replace("<<first>>", second)
        swap = "<!-- page -->\n\n"+swap
        program = printed.client(STOP, swap)
        self.assertLess(program.index("Client.Stop.splitGap"), program.index("Client.Stop.gaps"))
        for name, loc in matches.items():
            line = swap[:swap.index(loc.tex)].count("\n")+1
            self.assertIn(f"-- {STOP}.md:{line} p.{loc.page+1} {name}\n", program)
            self.assertIn(f"example : {printed.statement(loc.tex, name)} := Client.{name}\n", program)

    def test_missing_and_duplicate(self):
        text = printed.read(STOP)
        tex = printed.locate(STOP, text)["Stop.copy"].tex
        block = "$$\n"+tex+"\n$$"
        for left, right in (("~~~tex", "~~~"), ("```", "```"), ("<!--", "-->")):
            hidden = left+"\n"+block+"\n"+right
            with self.assertRaisesRegex(ValueError, "Stop.copy"):
                printed.client(STOP, text.replace(block, hidden))
            printed.client(STOP, text+"\n"+hidden)
        with self.assertRaisesRegex(ValueError, "duplicate Stop.copy"):
            printed.client(STOP, text+"\n"+block.replace("y^2", "y^{2}"))

    def test_spelling(self):
        text = printed.read(STOP)
        other = text.replace("y^2", "y^{2}").replace("_t", "_{t}").replace(r"\le4", r"\leq 4")
        self.assertEqual(printed.client(STOP, text), printed.client(STOP, other))
        tex = r"\forall x,y\in\mathbb Z, x^2=y^2"
        other = r"\forall x, y \in \mathbb{Z},\quad x^{2}=y^{ 2 }"
        self.assertEqual(printed.statement(tex), printed.statement(other))

    def test_lost_meaning(self):
        text = printed.read(STOP)
        for old, new, key in (
                (r"31\cdot16", "31 16", "Stop.splitGap"),
                (r"31\cdot16", r"31\quad 16", "Stop.splitGap"),
                ("a-A_t", "a-A", "Stop.account"),
                ("B_t-b", "B-b", "Stop.account"),
                ("D-d_t", "D-d", "Stop.account"),
                ("d_t=A_t-B_t", "d_t=A-B_t", "signed difference"),
                ("D=a-b", "D=b-a", "signed difference")):
            with self.subTest(new=new), self.assertRaisesRegex(ValueError, key):
                printed.client(STOP, text.replace(old, new))
        with self.assertRaisesRegex(ValueError, "product"):
            printed.statement("31 16=496", "Stop.splitGap")
        with self.assertRaisesRegex(ValueError, "unbound variable A"):
            printed.statement("D-d_t=(a-A)+(B_t-b)", "Stop.account")
        with self.assertRaisesRegex(ValueError, "signed difference"):
            printed.client(STOP, text.replace("D=a-b", "D=b-a")+"\n\nElsewhere $D=a-b$.\n")

    def test_friday(self):
        text = printed.read(STOP)
        actual = printed.friday(text)
        self.assertEqual(actual.tex,
                         "∀ a b : Int, (4 ≤ a ∧ b ≤ 4 ∧ a ≤ 4 ∧ b ≥ 4) → (a = 4 ∧ b = 4)")
        with self.assertRaisesRegex(ValueError, "layout"):
            printed.friday("\n".join(text.splitlines()[:actual.line]))
        for old, new in ((r"$b\ge4$", r"$b\ge3$"), (r"$a\le4$", r"$a\le5$"),
                         (r"$b\ge4$", r"$b\le4$"), ("Monday | $(2,6)$", "Monday | $(4,4)$"),
                         ("Tuesday | $(4,4)$", "Tuesday | $(3,4)$"), ("| Thursday |", "| Friday |"),
                         ("Wednesday | $(4,4)$ | |", r"Wednesday | $(4,4)$ | $a\le4$ |")):
            with self.subTest(new=new), self.assertRaises(ValueError):
                printed.client(STOP, text.replace(old, new))
        # Keep Thursday's cap. With Friday weakened, (4,3) is still possible.
        prefix = [(2, 6)] + [(4, 4)]*4
        with self.assertRaises(ValueError):
            list(printed.walk.date_pairs(prefix+[(4, 3)], {3: (4, None), 4: (None, 4)}))
        weaker = list(printed.walk.date_pairs(prefix+[(4, 3)], {3: (4, None), 4: (None, 3)}))
        self.assertIsNone(weaker[4][-1])
        self.assertEqual(weaker[5][-1], (5, 5))

    def test_scope_and_types(self):
        leaked = r"\forall x\in\mathbb Z, (\exists y\in\mathbb Z, y=x)\land y+x=x+y"
        with self.assertRaisesRegex(ValueError, "unbound variable y"):
            printed.statement(leaked)
        good = leaked.replace("y+x=x+y", r"(\exists y\in\mathbb Z, y+x=x+y)")
        self.assertEqual(printed.statement(good).count("∃ y : Int"), 2)
        with self.assertRaisesRegex(ValueError, "domain"):
            printed.statement("1-2=0")
        with self.assertRaisesRegex(ValueError, "domain"):
            printed.statement(r"(\exists x\in\mathbb N,x=x)\land 1-2=0")
        for letter, domain in printed.DOMAINS.items():
            tex = r"\forall x\in\mathbb "+letter+",1-2=0"
            self.assertIn(f"(1 : {domain}) - (2 : {domain}) = (0 : {domain})", printed.statement(tex))
        with self.assertRaisesRegex(ValueError, "mixed"):
            printed.statement(r"\forall x\in\mathbb Z, (\exists y\in\mathbb N, y=x)")

    def test_vocabulary(self):
        for bad in [r"\forall x\in\mathbb R,\quad x=y",
                    r"\forall m\in\mathbb Z,\quad \gcd(m,n)=m",
                    r"\forall x,x\in\mathbb R,\quad x=x",
                    r"\forall x\in\mathbb R,\quad x=\sqrt{x^2}",
                    r"\forall x\in\mathbb R,\quad x=x^12",
                    r"\forall c\in\mathbb R,\quad \mathcal{R}(c)",
                    r"\forall i\in\mathbb Z,\quad i=i := by decide"]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                printed.statement(bad)
        for bad, proof in ((r"\mathcal{W}(m,j)", "Halves.cyclic"),
                           (r"\mathcal{C}(64,3,9)", "Halves.cyclic"),
                           (r"\forall m\in\mathbb N,\quad \mathcal{W}(m,j)", "NearScale.date"),
                           (r"\forall c\in\mathbb R,\quad \mathcal{R}(x)", "SignSlip.window")):
            with self.assertRaises(ValueError):
                printed.statement(bad, proof)
        # Identical notation has distinct declared meanings on these sheets.
        for module in ("SignSlip", "GaugeSlip", "OrderSlip", "CutSlip"):
            code = printed.statement(r"\forall c\in\mathbb R,\quad \mathcal{R}(c)", module+".window")
            self.assertIn("Client."+module+".change", code)


class Printed(TestCase):
    @classmethod
    def setUpClass(cls):
        modules = [module for _, group in MANUSCRIPTS.values() for module in group.split()]
        subprocess.run(["lake", "build", *("Client."+m for m in modules)],
                       cwd=printed.ROOT, check=True)

    def test_pages(self):
        for paper in MANUSCRIPTS:
            with self.subTest(paper=paper):
                printed.verify(printed.client(paper, printed.read(paper)))

    def test_changes(self):
        # First check that the altered manuscript loses the intended expression.
        # Then feed that altered expression directly to its own proof. Batch Lean
        # calls but require an individual diagnostic at each exact line and name.
        for paper in MANUSCRIPTS:
            text = printed.read(paper)
            found = printed.locate(paper, printed.visible(text))
            lines = printed.preamble(paper).splitlines()
            expected = {}
            for proof, before, after in MUTATIONS:
                if proof not in printed.PAGES[paper]:
                    continue
                registered = printed.PAGES[paper][proof]
                self.assertEqual(registered.count(before), 1, proof)
                altered = registered.replace(before, after)
                original = found[proof].tex
                source = text.splitlines()
                start = found[proof].line - 1
                end = start+len(original.splitlines())
                self.assertEqual("\n".join(source[start:end]), original)
                source[start:end] = [altered]
                with self.assertRaisesRegex(ValueError, "changed display.*"+proof):
                    printed.client(paper, "\n".join(source))
                goal = printed.statement(altered, proof)
                self.assertNotEqual(goal, printed.statement(original, proof))
                lines.append(f"example : {goal} := Client.{proof}")
                expected[len(lines)] = proof
            result = subprocess.run(["lake", "env", "lean", "--json", "--stdin"], cwd=printed.ROOT,
                                    input="\n".join(lines)+"\n", text=True, stdout=subprocess.PIPE)
            self.assertNotEqual(result.returncode, 0)
            messages = [json.loads(line) for line in result.stdout.splitlines()]
            errors = [m for m in messages if m["severity"] == "error"]
            self.assertCountEqual([m["pos"]["line"] for m in errors], list(expected), result.stdout)
            for m in errors:
                proof = expected[m["pos"]["line"]]
                self.assertEqual(m["data"].splitlines()[:2], ["Type mismatch", "  Client."+proof],
                                 m["data"])

    def test_diagnostics(self):
        program = printed.client(STOP, printed.read(STOP))
        with self.assertRaisesRegex(ValueError, r"when-may-i-stop.md:\d+ p.\d+ Stop.copy: Type mismatch"):
            printed.verify(program.replace("(2 : Int) * x", "(3 : Int) * x"))
        with self.assertRaisesRegex(ValueError, "Stop.friday: Type mismatch"):
            printed.verify(program.replace("b ≥ 4", "b ≥ 3"))
        with self.assertRaisesRegex(ValueError, "Unknown identifier"):
            printed.verify(program+'example : z = z := rfl\n')
        # Lean would decide this with untyped numerals and natural subtraction.
        false_claim = printed.statement(r"\forall x\in\mathbb Z, 1-2=0")
        with self.assertRaisesRegex(ValueError, "false"):
            printed.verify(program+f"example : {false_claim} := by intro; decide\n")
