"""Keep the paper's imports and printed Lean example usable in a flat copy."""
import re
from pathlib import Path
from unittest import TestCase

ROOT = Path(__file__).resolve().parents[1]
PAPER = (ROOT / "paper/which-ten.md").read_text()


class Imports(TestCase):
    def test_links_to_operations(self):
        names = re.findall(r"\[`Dovetail\.(\w+)`\]\(([^)]+)\)", PAPER)
        self.assertTrue(names)
        for module, url in names:
            path = "Dovetail/" + module + ".lean"
            self.assertTrue(url.endswith("/" + path), url)
            self.assertTrue((ROOT / path).is_file(), path)
        for link in re.findall(r"\]\(https://github.com/Protonk/Dovetail/blob/main/([^)]*\.lean)\)", PAPER):
            self.assertTrue((ROOT / link).is_file(), link)

    def test_printed_clock(self):
        program, = re.findall(r"~~~lean\n(.*?)~~~", PAPER, re.S)
        # This independent transcription is compiled by scripts/check.sh.
        self.assertEqual(program.strip(),
                         (ROOT / "reports/sol-15/work/S.lean").read_text().strip())
