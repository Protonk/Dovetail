"""Independent controls for the comparison reader and the proposal generator."""
import itertools
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

from comparison_check import check, check_scale, parse, rocq_source, scale_source
from comparison_search import search, search_scale, Unfinished
from machine import EXAMPLES, SCALE_EXAMPLES, loop, packet, rooms

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT/"scripts/certify"


def verdict(problem, **options):
    return check(problem, search(problem, **options))["result"]


class Machine(unittest.TestCase):
    def test_first_and_orders(self):
        run = subprocess.check_output([RUN, "demo", "--json"], text=True)
        self.assertEqual(run, (ROOT/"reports/machine/first.txt").read_text())
        for line in run.splitlines():
            receipt = json.loads(line)
            problem = EXAMPLES[receipt["case"]]()
            for order in ("first", "last", "sparse"):
                self.assertEqual(verdict(problem, order=order), receipt["result"])

    def test_389_and_two_dates(self):
        proof = {"weights": [1, 10]}
        self.assertEqual(check(EXAMPLES["389-period"](), proof)["sum"], [998560, 0])
        self.assertEqual(verdict(EXAMPLES["389-early"]()), "survives")
        # On the period-only timetable the pair first appeared at 1.
        # The descent at 3 protects just one entry. Suppress either protection.
        for give_cap, give_period in itertools.product((False, True), repeat=2):
            signed = []
            for t in (1, 2, 3, 4):
                period = give_period and t >= 4
                floor = t >= 2 and verdict(EXAMPLES["389-period" if period else "389-early"]()) == "excluded"
                if verdict(rooms(give_cap and t >= 3, floor)) == "excluded":
                    signed.append((1, t))
            self.assertEqual(signed, [(1, 4)] if give_cap and give_period else [])

    def test_joined_survivors(self):
        for key in ("stein", "53771", "997"):
            problem = EXAMPLES[key]()
            vector = search(problem)["vector"]
            x, scale, joined = vector
            self.assertEqual(x, joined)
            self.assertGreater(scale, 0)
            self.assertEqual(verdict(problem), "survives")
            if key == "stein":
                self.assertLess(x*10**267, scale)
            else:
                self.assertGreater(x*10, 8*scale)

    def test_loop_and_lost_charge(self):
        self.assertEqual(verdict(loop(10, 10, 0, 0, 0, 0)), "excluded")
        self.assertEqual(verdict(loop(10, 10, 0, 0, 10, 0)), "survives")
        # In a contractive loop with nonnegative gains the same result
        # follows from a single integer comparison.
        for p, q, a, b, c in itertools.product(range(3), repeat=5):
            if p*q >= 4:
                continue
            self.assertEqual(verdict(loop(2, p, q, a, b, c)) == "excluded",
                             p*q+2*a+p*(b+c) < 4)
        # The cost shrinks just as fast as the margin, regardless of precision.
        for d in (1, 100, 10**100):
            self.assertEqual(verdict(loop(d, d, d-1, 0, 0, 1)), "survives")

    def test_exhaustive_two_columns(self):
        # At magnitude one, every finite endpoint has denominator 1
        # and is in {-1,0,1}. Try these three independently of elimination.
        rows = list(itertools.product((-1, 0, 1), repeat=2))
        for r in itertools.product(rows, repeat=3):
            problem = packet(["y"], list(map(list, r)))
            feasible = any(all(a+b*y <= 0 for a, b in r) for y in (-1, 0, 1))
            self.assertEqual(verdict(problem) == "survives", feasible)

    def test_fractional_chain_and_empty_table(self):
        # y = x/3 and z = -y/7 force clearing both denominators.
        problem = packet(["y", "z"], [[1, -3, 0], [-1, 3, 0], [0, 1, 7], [0, -1, -7]])
        for order in ("first", "last"):
            self.assertEqual(search(problem, order=order), {"vector": [21, 7, -1]})
        self.assertEqual(verdict(packet([], [])), "survives")
        self.assertEqual(verdict(packet([], [[0], [0]])), "survives")
        self.assertEqual(verdict(packet([], [[-1], [1]])), "excluded")

    def test_same_checker_different_producers(self):
        for k in (0, 1, 20):
            later = [packet([], [[int(t > k)]]) for t in range(k+2)]
            never = [packet([], [[0]]) for _ in later]
            self.assertEqual(later[:-1], never[:-1])
            self.assertEqual(verdict(later[-1]), "excluded")
            self.assertEqual(verdict(never[-1]), "survives")
            for finite in (later, never):
                for problem in finite:
                    self.assertLessEqual(problem["rows"][0][0]*0, 0)

    def test_tampering_and_wrong_inputs(self):
        given = EXAMPLES["389-period"]()
        for bad in ([0, 0], [1, -10], [1, 9], [1, 10, 0], [True, 10], [1.0, 10]):
            with self.assertRaises(ValueError):
                check(given, {"weights": bad})
        for bad in ({"vector": [0, 0]}, {"vector": [1, 1]}, {"result": "open"},
                    {"weights": [1, 10], "complete": True}):
            with self.assertRaises(ValueError):
                check(given, bad)
        with self.assertRaises(ValueError):
            check({**given, "assume": True}, {"weights": [1, 10]})
        with self.assertRaises(ValueError):
            check(packet(["x"], [[1]]), {"weights": [1]})
        with self.assertRaises(ValueError):
            check(packet(["magnitude"], [[1, 0]]), {"weights": [1]})
        with self.assertRaises(ValueError):
            parse('{"weights":[1],"weights":[2]}')
        # A false friend at the threshold is rejected by the original table.
        with self.assertRaises(ValueError):
            check(EXAMPLES["boundary"](), search(loop(10, 10, 0, 0, 0, 0)))

    def test_budget_and_plain_replay(self):
        with self.assertRaises(Unfinished):
            search(EXAMPLES["389-period"](), budget=0)
        self.assertEqual(verdict(EXAMPLES["389-period"](), budget=1), "excluded")
        with tempfile.TemporaryDirectory() as path:
            problem = Path(path)/"table.json"
            problem.write_text(subprocess.check_output([RUN, "show", "@389-period"], text=True))
            run = subprocess.run([RUN, "search", problem, "--budget", "0"],
                                 text=True, capture_output=True)
            self.assertEqual(run.returncode, 2)
            self.assertEqual(json.loads(run.stdout)["result"], "open")
            for proof, code in ((run.stdout, 1), ('{"weights":[1,10]}', 0)):
                replay = subprocess.run([RUN, "check", problem, "-"], input=proof,
                                        text=True, capture_output=True)
                self.assertEqual(replay.returncode, code)

    def test_partial_evidence(self):
        for p, stage in ((packet(["scale"], [[1, 1], [-1, -1]]), "base"),
                         (packet(["scale", "z"], [[0, 1, 1], [0, 1, -1]]), "direction")):
            result = subprocess.run([RUN, "search", "-", "--scale", "--budget", "0"],
                                    input=json.dumps(p), text=True, capture_output=True)
            self.assertEqual(result.returncode, 2)
            receipt = json.loads(result.stdout)
            self.assertEqual(receipt["stage"], stage)
            self.assertEqual(receipt["pairs"], 0)
            if stage == "base":
                self.assertNotIn("base", receipt)
            else:
                self.assertEqual(check(p, receipt["base"])["result"], "survives")
                self.assertEqual(receipt["base"]["vector"], [1, 0, 0])

    def test_kernel_unavailable(self):
        import sys
        for proof, status in (([1, 10], 3), ([1, 9], 1)):
            proc = subprocess.run([sys.executable, RUN, "check", "@389-period", "-", "--rocq"],
                                  input=json.dumps({"weights": proof}), text=True,
                                  capture_output=True, env={"PATH": ""})
            self.assertEqual(proc.returncode, status)
            self.assertEqual(proc.stdout, "")

    def test_columns_and_slack(self):
        def render(name):
            return rocq_source(packet([name], [[0, 1]]), {"vector": [1, -1]})
        self.assertNotEqual(render("outward"), render("return"))
        self.assertIn("integer_slack packet [1; -1] = [1]", render("return"))
        self.assertIn("named_table", render("return"))

    def test_precision(self):
        run = subprocess.check_output([RUN, "demo", "--scale", "--json"], text=True)
        self.assertEqual(run, (ROOT/"reports/machine/scale-first.txt").read_text())
        for key, make in SCALE_EXAMPLES.items():
            for order in ("first", "last", "sparse"):
                p = make()
                receipt = check_scale(p, search_scale(p, order=order))
                if key == "389-period":
                    self.assertEqual(receipt["result"], "excluded")
                elif key in ("389-early", "stein"):
                    self.assertEqual(receipt["result"], "unbounded")
                    self.assertEqual(receipt["direction"][:2], [0, 1])
                else:
                    self.assertEqual(receipt["result"], "bounded")
                    d = {"997": 2, "53771": 1, "389-gap": 145}[key]
                    self.assertEqual(receipt["if_added"][0], d)
                    self.assertEqual(verdict({**p, "rows": [receipt["if_added"], *p["rows"]]}),
                                     "excluded")
        self.assertEqual(verdict(packet(["scale"], [[144, -1], [-144, 1]])), "survives")

    def test_precision_with_signed_auxiliary(self):
        p = packet(["scale", "y"], [[2, -1, 0], [0, 1, 2], [0, -1, -2]])
        proof = search_scale(p)
        self.assertEqual(check_scale(p, proof)["direction"], [0, 2, -1])
        for d in (1, 2, 10**500):
            v = [i+d*j for i, j in zip(proof["base"]["vector"], [0, 2, -1])]
            check({**p, "rows": [[d, -1, 0], *p["rows"]]}, {"vector": v})
        with self.assertRaises(ValueError):
            check_scale(p, {**proof, "direction": {"vector": [1, 0]}})
        with self.assertRaises(ValueError):
            check_scale(p, {"base": proof["base"]})
        with self.assertRaises(ValueError):
            check_scale(EXAMPLES["loop"](), proof)
        q = packet(["scale", "y"], [[0, 1, -2], [-5, 0, 3]])
        self.assertEqual(check_scale(q, search_scale(q))["if_added"], [4, -1, 0])
        self.assertEqual(verdict({**q, "rows": [[3, -1, 0], *q["rows"]]}), "survives")
        with self.assertRaises(ValueError):
            check_scale(q, proof)

    def test_generated_clients(self):
        # Compile the actual reports without compiling any user-controlled text.
        with tempfile.TemporaryDirectory() as path:
            work = Path(path)
            (work/"Dovetail").mkdir()
            libs = [f"Dovetail/{name}.v" for name in ("Comparisons", "Elimination", "Scale")]
            for lib in libs:
                (work/lib).write_bytes((ROOT/lib).read_bytes())
            text = []
            for i, make in enumerate(EXAMPLES.values()):
                problem = make()
                proof = search(problem)
                text.append(f"Module Test{i}.\n{rocq_source(problem, proof)}End Test{i}.\n")
            for i, make in enumerate(SCALE_EXAMPLES.values()):
                p = make()
                src = scale_source(p, search_scale(p))
                text.append(f"Module ScaleTest{i}.\n{src}End ScaleTest{i}.\n")
            p = packet(["x. End Test0."], [[1, 0]])
            self.assertNotIn("Test0", rocq_source(p, search(p)))
            (work/"Replay.v").write_text("".join(text))
            for source in (*libs, "Replay.v"):
                subprocess.run(["rocq", "compile", "-q", "-Q", "Dovetail", "Dovetail", source],
                               cwd=work, check=True, capture_output=True)


if __name__ == "__main__":
    unittest.main()
