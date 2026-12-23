"""The displayed formulas themselves must elaborate against independent proofs."""
import subprocess
from unittest import TestCase

import printed


class Printed(TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run(["lake", "build", "Client.Lantern", "Client.FourSlips", "Client.Turnpike", "Client.Diary",
                        "Client.CutJoin", "Client.CutString", "Client.NearJoin", "Client.AgainJoin", "Client.SeamJoin",
                        "Client.Stop", "Client.ExactJoin"],
                       cwd=printed.ROOT, check=True)

    def test_pages(self):
        for paper in printed.PAGES:
            printed.verify(printed.client(paper, printed.read(paper)))

    def test_changes(self):
        # Change one goal at a time. Each variant must still parse.
        expected = {(p, i) for p in printed.PAGES
                    for i, line in enumerate(printed.client(p, printed.read(p)).splitlines())
                    if line.startswith("example :")}
        checked = set()
        for paper, before, after in [
            ("which-ten", r"404262504570", r"404262504571"),
            ("which-ten", r"2exy", r"3exy"),
            ("which-ten", r"3\le7e", r"4\le7e"),
            ("which-ten", r"2t-3s", r"2t-2s"),
            ("start-at-the-other-end", r"xu+yv", r"xu-yv"),
            ("start-at-the-other-end", r"lw\le py", r"lw<py"),
            ("start-at-the-other-end", r"2x(y-x)", r"3x(y-x)"),
            ("start-at-the-other-end", r"9+(4+3z)", r"8+(4+3z)"),
            ("how-deep", r"3l\le 2b", r"3l<2b"),
            ("how-deep", r"3\cdot45^2", r"2\cdot45^2"),
            ("how-deep", r"d-x<b", r"d-x<0"),
            ("how-deep", r"x<b \land", r"x\le b \land"),
            ("how-deep", r"256e^2", r"250e^2"),
            ("how-deep", r"p\ne q", r"p=q"),
            ("lift-the-string", r"a-bD", r"a+bD"),
            ("lift-the-string", r"74^2L", r"84^2L"),
            ("lift-the-string", r"x^2=y^2 \land ((x", r"x^2=y^2+1 \land ((x"),
            ("lift-the-string", r"1-2d\le 1-2x", r"1-d\le 1-2x"),
            ("when-may-i-stop", r"2\cdot55+2", r"2\cdot55+1"),
            ("when-may-i-stop", r"9\cdot55+1", r"9\cdot55+2"),
            ("when-may-i-stop", r"2x(y-x)", r"2y(y-x)"),
            ("when-may-i-stop", r"(B_t-b)", r"(b-B_t)"),
            ("which-ten", r"ar-bp=1\Rightarrow", r"ar-bp=2\Rightarrow"),
            ("which-ten", r"7u+24v<24", r"7u+24v<25"),
            ("which-ten", r"i+25\le55", r"i+25\le54"),
            ("which-ten", r"55\mid16", r"54\mid16"),
            ("start-at-the-other-end", r"v<qw)\Rightarrow0<t", r"v<qw)\Rightarrow1<t"),
            ("start-at-the-other-end", r"24e+7d=1", r"24e+7d=2"),
            ("start-at-the-other-end", r"0<y\iff e<g", r"0<y\iff e\le g"),
            ("start-at-the-other-end", r"1-h<c)\Rightarrow1", r"1-h<c)\Rightarrow2"),
            ("how-deep", r"v=1-g\iff u=0", r"v=1-g\iff u=1"),
            ("how-deep", r"e<e+d-x", r"e<e+d-2x"),
            ("how-deep", r"(e-d)+d=e", r"(e-d)+d=d"),
            ("how-deep", r"31-(n-24)=55-n", r"31-(n-24)=56-n"),
            ("lift-the-string", r"y<9\iff1-e<x", r"y<9\iff1-e\le x"),
            ("lift-the-string", r"512h\le96", r"512h\le97"),
            ("lift-the-string", r"x+54z=7-d", r"x+54z=7+d"),
            ("lift-the-string", r"v=55\iff u=24", r"v=55\iff u=25"),
            ("which-ten", r"b+j=1", r"b+j=2"),
            ("which-ten", r"(j=k\lor j+k=t)", r"(j=k\lor j-k=t)"),
            ("which-ten", r"2p=2s+1-s", r"2p=2s+1+s"),
            ("which-ten", r"20q-12p+1", r"20q-12p-1"),
            ("start-at-the-other-end", r"2(a-b)=12v", r"2(a+b)=12v"),
            ("start-at-the-other-end", r"a+2h=b\land0", r"a+h=b\land0"),
            ("start-at-the-other-end", r"(2n+1)(n+8)", r"(2n+1)(n+7)"),
            ("start-at-the-other-end", r"e<3(1-x^2)", r"e<2(1-x^2)"),
            ("how-deep", r"d+1=m", r"d+2=m"),
            ("how-deep", r"c=1\land d=41", r"c=1\land d=40"),
            ("how-deep", r"2u+v=1\land u+2v", r"2u+v=1\land u+3v"),
            ("how-deep", r"3(b+y)=2", r"3(b+y)=1"),
            ("lift-the-string", r"76^2 L<", r"77^2 L<"),
            ("lift-the-string", r"88-12j=88-12k", r"88-12j=88-11k"),
            ("lift-the-string", r"3(2d+1)(d+8)", r"3(2d+1)(d+9)"),
            ("lift-the-string", r"76+(88-12k)", r"75+(88-12k)"),
            ("which-ten", "m^2(1-s)=2j^2", "m^2(1-s)=j^2"),
            ("which-ten", "61b=-1332a", "61b=-1331a"),
            ("which-ten", r"eB\le1", r"eB\le2"),
            ("which-ten", "(s+t)(d-1)-(v-s)", "(s+t)(d-1)+(v-s)"),
            ("which-ten", r"a-x\land a-x\le a", r"a-x\land a-x<a"),
            ("which-ten", r"3-x\le e)\Rightarrow1", r"3-x\le e)\Rightarrow2"),
            ("which-ten", "N+d<2L", r"N+d\le2L"),
            ("start-at-the-other-end", r"d<h)\land", r"d\le h)\land"),
            ("start-at-the-other-end", "A-i^2-(m-i+1)", "A-i^2-(m-i)"),
            ("start-at-the-other-end", r"2(u+v)\le2+u^2", r"2(u+v)\le1+u^2"),
            ("start-at-the-other-end", "x-y-2z", "x-y-3z"),
            ("start-at-the-other-end", "n^2s=1", "ns=1"),
            ("start-at-the-other-end", r"6(x-z)\le1", r"7(x-z)\le1"),
            ("how-deep", "2(m-2j^2)a", "2(m-j^2)a"),
            ("how-deep", r"4j^3", r"3j^3"),
            ("how-deep", "11500000r", "1150000r"),
            ("how-deep", "2(x-y)(x+y)", "2(x-y)(x-y)"),
            ("how-deep", "12(u-(p-1))", "13(u-(p-1))"),
            ("how-deep", r"\mathcal{C}(64,3,9)", r"\mathcal{C}(64,13,9)"),
            ("lift-the-string", r"\Rightarrow L=n^2S", r"\Rightarrow L=nS"),
            ("lift-the-string", r"729\le L\\", r"730\le L\\"),
            ("lift-the-string", r"n^2u-4q\le4", r"n^2u-4q\le6"),
            ("lift-the-string", "16Y=v^2 L", "4Y=v^2 L"),
            ("lift-the-string", r"162^2 L", r"16^2 L"),
            ("which-ten", "2a+4b+8c+16d", "2a+4b+8c+15d"),
            ("which-ten", "-290+11a-4b+c", "-290+11a-5b+c"),
            ("which-ten", r"x-83\le e", r"x-84\le e"),
            ("which-ten", r"-2e\le w\land w\le2e", r"-2e\le w\land w\le e"),
            ("start-at-the-other-end", "-5a+11b-4c+d", "-5a+10b-4c+d"),
            ("start-at-the-other-end", r"a<-c\land b<-c", r"a<c\land b<-c"),
            ("start-at-the-other-end", r"0<n-k\land", r"1<n-k\land"),
            ("how-deep", "27-25s=2", "27-24s=2"),
            ("how-deep", "2b-v<1", r"2b-v\le1"),
            ("how-deep", r"15m\le16p", r"16m\le16p"),
            ("how-deep", "s(b-a)-(v-sa)", "s(b-a)+(v-sa)"),
            ("how-deep", r"y-x\le2e", r"y-x\le e"),
            ("lift-the-string", "a(2j-1)+b", "a(2j+1)+b"),
            ("lift-the-string", "4c+d=3e+f+g", "4c+d=3e-f+g"),
            ("lift-the-string", r"11e\le8m", r"11e\le7m"),
            ("lift-the-string", "1-u-x", "1+u-x"),
            ("lift-the-string", r"x=1-a\land y=1-b", r"x=1-a\land y=b"),
            ("lift-the-string", r"x=a\land y=(k-1)a+1", r"x=a\land y=(k-1)a+2"),
            ("which-ten", r"x=8\lor x=9", r"x=7\lor x=9"),
            ("which-ten", r"l-x\le m", r"l-x\le m+1"),
            ("start-at-the-other-end", "6e<1", r"6e\le1"),
            ("start-at-the-other-end", "2p<19", "2p<18"),
            ("how-deep", r"\mathcal{B}(t,x)", r"\mathcal{B}(x,t)"),
            ("how-deep", "u+v+w=d", "u+v-w=d"),
            ("which-ten", "t=p-q", "t=p+q"),
            ("which-ten", r"il-jk\ne0\land ", ""),
            ("which-ten", r"3\mid(i-j-k+l)", r"3\mid(i-j+k+l)"),
            ("which-ten", "t=p-(n-1)q", "t=p-nq"),
            ("which-ten", r"\gcd(m,n)", "n"),
            ("start-at-the-other-end", "l-2m+r=2x", "l-2m+r=x"),
            ("start-at-the-other-end", r"2A\le C|b|", r"2A<C|b|"),
            ("start-at-the-other-end", "(2a)(2u)+c(4w)", "(2a)(2u)+c(2w)"),
            ("start-at-the-other-end", r"h\ne0\land h^2=k^2", "h^2=k^2"),
            ("start-at-the-other-end", r"h\ne0\land k\ne0", r"k\ne0"),
            ("start-at-the-other-end", r"h^2=k^2\land ", ""),
            ("start-at-the-other-end", r"k\ne0\land ", ""),
            ("start-at-the-other-end", r"h^2d\le Ck^2|b|", r"k^2d\le Ch^2|b|"),
            ("start-at-the-other-end", r"2u\le a+b", "2u<a+b"),
            ("how-deep", "16(ac-b^2)", "4(ac-b^2)"),
            ("how-deep", "=-n(ad-bc)", "=n(ad-bc)"),
            ("how-deep", "1082768", "1088639"),
            ("how-deep", r"0\le B\land ", ""),
            ("how-deep", "(b+na)^2", "(b-na)^2"),
            ("lift-the-string", "i-k=-6", "i-k=6"),
            ("lift-the-string", "t(1+t)(p-q)", "t(1+t)(q-p)"),
            ("lift-the-string", "=t(2a)^2", "=t(2a)"),
            ("lift-the-string", "0<a", r"0\le a"),
            ("lift-the-string", r"5t\le4", "5t<4"),
            ("lift-the-string", "(1+u^2)v=1", "(1+u)v=1"),
            ("lift-the-string", "=(ma)^2", "=ma^2"),
            ("lift-the-string", r"w^2\le 2e+e^2", r"w^2\le 3e+e^2"),
            ("lift-the-string", "=r(16+r)", "=r(16-r)"),
            ("lift-the-string", r"3u\le10", r"3u\le15"),
            ("which-ten", "i+j=2k", "i+j=k"),
            ("which-ten", "h-l+|u|", "h-l-|u|"),
            ("which-ten", r"\mathcal{R}(c)\iff(1\le 2c", r"\mathcal{R}(c)\iff(1< 2c"),
            ("which-ten", r"3\mid 16m", r"3\mid 15m"),
            ("start-at-the-other-end", "=56r", "=56"),
            ("start-at-the-other-end", r"x=12\lor x=14", r"x=13\lor x=14"),
            ("start-at-the-other-end", r"1\le 2c\land c<1", r"1\le 2c\land c\le1"),
            ("start-at-the-other-end", r"p+u\le q", r"p+u<q"),
            ("how-deep", r"\iff 256\le c", r"\iff 255\le c"),
            ("how-deep", r"2\le 3c\land c<1", r"2\le 3c\land c\le1"),
            ("how-deep", r"468\le x-16", r"469\le x-16"),
            ("how-deep", r"9\le17-y", r"10\le17-y"),
            ("how-deep", "g(h-x^4y^2)", "g(h-x^2y)"),
            ("lift-the-string", "(1-q)-p=w", "(1-q)-p=2w"),
            ("lift-the-string", r"u\le a)", "u<a)"),
            ("lift-the-string", "256c<255", r"256c\le255"),
            ("lift-the-string", r"w=nu\land 0<u", r"w=nu\land 0\le u"),
            ("lift-the-string", "b-y<a-x", r"b-y\le a-x"),
            ("lift-the-string", "(n-1)m=(m-1)n", "(n-1)m=(m+1)n"),
            ("lift-the-string", r"14r\le15r+y-x", r"15r\le15r+y-x"),
        ]:
            with self.subTest(paper=paper, edit=before):
                body = printed.read(paper)
                altered = printed.client(paper, body.replace(before, after))
                original = printed.client(paper, body).splitlines()
                variant = altered.splitlines()
                self.assertEqual(len(original), len(variant))
                changed = [i for i, (x, y) in enumerate(zip(original, variant)) if x != y]
                self.assertEqual(len(changed), 1)
                output = subprocess.run(["lake", "env", "lean", "--stdin"], cwd=printed.ROOT,
                                        text=True, input=altered, stdout=subprocess.PIPE,
                                        stderr=subprocess.STDOUT)
                self.assertNotEqual(output.returncode, 0)
                self.assertIn("type mismatch", output.stdout.lower())
                checked.add((paper, changed[0]))
        self.assertEqual(checked, expected)

    def test_vocabulary(self):
        for bad in [r"\forall x\in\mathbb R,\quad x=y",
                    r"\forall m\in\mathbb Z,\quad \gcd(m,n)=m",
                    r"\forall x,x\in\mathbb R,\quad x=x",
                    r"\forall x\in\mathbb R,\quad x=\sqrt{x^2}",
                    r"\forall c\in\mathbb R,\quad \mathcal{R}(c)",
                    "0 = 0 := by decide"]:
            with self.assertRaises(ValueError):
                printed.statement(bad)
        for bad in (r"\mathcal{W}(m,j)", r"\mathcal{C}(64,3,9)"):
            with self.assertRaises(ValueError):
                printed.statement(bad, "which-ten")
        with self.assertRaises(ValueError):
            printed.statement(r"\forall m\in\mathbb N,\quad \mathcal{W}(m,j)", "how-deep")
        p = "which-ten"
        with self.assertRaises(ValueError):
            printed.statement(r"\forall c\in\mathbb R,\quad \mathcal{R}(x)", p)
        with self.assertRaises(ValueError):
            printed.client(p, printed.read(p).replace(r"2\mid(s-t)", "2$$"))
