"""Controls for the source reader and the Lean declaration audit."""
from pathlib import Path
import os
import runpy
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Sources(unittest.TestCase):
    def test_code_math_and_ranges(self):
        old = Path.cwd()
        try:
            read = runpy.run_path(str(ROOT/"scripts/library.py"))["check_references"]
        finally:
            os.chdir(old)
        doc = ROOT/"CLAIMS.md"
        read(doc, "~~~ocaml\ntype step = STOP | GO\nlet steps = [STOP]\n~~~")
        read(doc, "```ocaml\nlet steps = [STOP]\n```\n[BOBER@4–5]")
        read(doc, "Evaluate $[k]([m]P)$.\n$$\n[(x+1)](A-x)\n$$")
        read(doc, r"Inline `[STOP]` beside [BOBER@4,5].")
        for bad in ("[STOP]", "[BOBER@4000–5000]", "[BOBER@4–5000]", "[BOBER@4 – 5000]", "[BOBER@5–4]",
                    "[BOBER@4,5000]", "[BOBER@4–5 and WILES@4000]", "[a](missing.md)", "[guide](README.md#reproduce)"):
            with self.subTest(bad=bad), self.assertRaises(SystemExit):
                read(doc, bad)


class Declarations(unittest.TestCase):
    def test_assumptions_after_import(self):
        program = runpy.run_path(str(ROOT/"scripts/lean_audit.py"))["program"]
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)/"Extra.lean"
            for body, ok in [("-- axiom or sorry in a comment\ntheorem done : True := trivial", True),
                             ("namespace A\n  axiom extra : True\nend A", False),
                             ("theorem extra : True := by sorry", False)]:
                p.write_text(body+"\n")
                subprocess.run(["lean", "-R", tmp, "-o", p.with_suffix(".olean"), p],
                               cwd=ROOT, capture_output=True, check=True)
                run = subprocess.run(["lean", "--stdin"], text=True, input=program(["Extra"]),
                                     env=dict(os.environ, LEAN_PATH=tmp), cwd=ROOT,
                                     capture_output=True)
                self.assertEqual(run.returncode == 0, ok, run.stdout+run.stderr)
                if not ok:
                    self.assertIn("Unexpected axiom", run.stdout)
