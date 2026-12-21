"""Printing a connection requires a reviewed claim and a checked theorem."""
from pathlib import Path
import runpy
import unittest


ROOT = Path(__file__).resolve().parents[1]
check = runpy.run_path(str(ROOT/'scripts/connections'))


class Footnotes(unittest.TestCase):
    def setUp(self):
        self.source = (ROOT/'Dovetail/Connections.v').read_text()
        self.guide = (ROOT/'Dovetail/Connections.md').read_text()
        self.papers = {p: (ROOT/f'paper/{p}.md').read_text() for p in check['PAPERS']}

    def test_correspondence(self):
        check['check_notes'](self.source, self.papers, self.guide)
        for old, new in [('by 121. [Proof]', 'by 12. [Proof]'),
                         ('#replay)', '#bend)'),
                         ('[^replay]:', '[^unknown]:'),
                         ('#replay)\n', '#replay)\n    Extra conclusion.\n')]:
            bad = self.papers.copy()
            bad['which-ten'] = bad['which-ten'].replace(old, new)
            with self.assertRaises(ValueError, msg=old):
                check['check_notes'](self.source, bad, self.guide)

    def test_missing_or_incomplete(self):
        for src, guide in [(self.source.replace('Theorem replay', 'Theorem lost'), self.guide),
                           (self.source, self.guide.replace('## sampling', '## lost'))]:
            with self.assertRaises(ValueError):
                check['check_notes'](src, self.papers, guide)
        for bad in ['Admitted.', 'Proof. admit. Qed.', 'Axiom hidden : False.']:
            self.assertTrue(check['UNFINISHED'].search(bad))
