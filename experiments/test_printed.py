"""The displayed formulas themselves must elaborate against independent proofs."""
import subprocess
from unittest import TestCase

import printed


class Printed(TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run(["lake", "build", "Client.Lantern"], cwd=printed.ROOT, check=True)

    def test_pages(self):
        for paper in printed.PAGES:
            printed.verify(printed.client(paper, printed.read(paper)))

    def test_changes(self):
        # Each variant still parses. The mismatch must be seen by Lean.
        for paper, before, after in [
            ("which-ten", "t=p-q", "t=p+q"),
            ("which-ten", r"il-jk\ne0\land ", ""),
            ("which-ten", r"3\mid(i-j-k+l)", r"3\mid(i-j+k+l)"),
            ("which-ten", "t=p-(n-1)q", "t=p-nq"),
            ("which-ten", r"\gcd(m,n)", "n"),
            ("start-at-the-other-end", "l-2m+r=2x", "l-2m+r=x"),
            ("start-at-the-other-end", r"2A\le C|b|", r"2A<C|b|"),
            ("start-at-the-other-end", "(2a)(2u)+c(4w)", "(2a)(2u)+c(2w)"),
            ("start-at-the-other-end", r"h\ne0\land ", ""),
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
        ]:
            with self.subTest(paper=paper, edit=before):
                body = printed.read(paper)
                altered = printed.client(paper, body.replace(before, after))
                self.assertNotEqual(altered, printed.client(paper, body))
                output = subprocess.run(["lake", "env", "lean", "--stdin"], cwd=printed.ROOT,
                                        text=True, input=altered, stdout=subprocess.PIPE,
                                        stderr=subprocess.STDOUT)
                self.assertNotEqual(output.returncode, 0)
                self.assertIn("type mismatch", output.stdout.lower())

    def test_vocabulary(self):
        for bad in [r"\forall x\in\mathbb R,\quad x=y",
                    r"\forall m\in\mathbb Z,\quad \gcd(m,n)=m",
                    r"\forall x,x\in\mathbb R,\quad x=x",
                    r"\forall x\in\mathbb R,\quad x=\sqrt{x^2}",
                    "0 = 0 := by decide"]:
            with self.assertRaises(ValueError):
                printed.statement(bad)
        p = "which-ten"
        with self.assertRaises(ValueError):
            printed.client(p, printed.read(p).replace(r"2\mid(s-t)", "2$$"))
