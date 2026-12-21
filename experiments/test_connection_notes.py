"""Printing a connection requires a reviewed claim and a checked theorem."""
from pathlib import Path
import runpy
import unittest


ROOT = Path(__file__).resolve().parents[1]
check = runpy.run_path(str(ROOT/'scripts/connections'))


class Footnotes(unittest.TestCase):
    def setUp(self):
        self.sources = {module: (ROOT/f'Dovetail/{module}.v').read_text()
                        for module in check['MODULES']}
        self.guide = (ROOT/'Dovetail/Connections.md').read_text()
        self.papers = {p: (ROOT/f'paper/{p}.md').read_text() for p in check['PAPERS']}

    def test_correspondence(self):
        check['check_notes'](self.sources, self.papers, self.guide)
        for old, new in [('by 121. [Proof]', 'by 12. [Proof]'),
                         ('#replay)', '#bend)'),
                         ('[^replay]:', '[^unknown]:'),
                         ('#replay)\n', '#replay)\n    Extra conclusion.\n')]:
            bad = self.papers.copy()
            bad['which-ten'] = bad['which-ten'].replace(old, new)
            with self.assertRaises(ValueError, msg=old):
                check['check_notes'](self.sources, bad, self.guide)

    def test_missing_or_incomplete(self):
        for src, guide in [({**self.sources, 'Connections': self.sources['Connections'].replace('Theorem replay', 'Theorem lost')}, self.guide),
                           (self.sources, self.guide.replace('## sampling', '## lost'))]:
            with self.assertRaises(ValueError):
                check['check_notes'](src, self.papers, guide)
        for bad in ['Admitted.', 'Proof. admit. Qed.', 'Axiom hidden : False.']:
            self.assertTrue(check['UNFINISHED'].search(bad))

    def test_module_link(self):
        for module in check['MODULES']:
            if module == 'Connections':
                continue
            wrong = self.guide.replace(f'{module}.v#L', 'Connections.v#L')
            self.assertNotEqual(wrong, self.guide)
            with self.assertRaises(ValueError):
                check['check_notes'](self.sources, self.papers, wrong)

    def test_duplicate_declarations(self):
        for duplicate in ('Definition second (x : nat) := x.',
                          'Theorem replay : True. Proof. exact I. Qed.'):
            sources = dict(self.sources)
            sources['Paired'] += '\n' + duplicate
            with self.assertRaisesRegex(ValueError, 'duplicate declaration'):
                check['declarations'](sources)

    def test_unchecked_new_module(self):
        sources = dict(self.sources)
        sources['Gaps'] += '\nAxiom hidden : False.'
        with self.assertRaisesRegex(ValueError, 'unchecked declaration in Gaps'):
            check['declarations'](sources)

    def test_malformed_note_and_duplicate_guide(self):
        sources = dict(self.sources)
        sources['Reflection'] = sources['Reflection'].replace(
            'Theorem grid_tie', 'Lemma grid_tie')
        with self.assertRaisesRegex(ValueError, 'malformed printed note'):
            check['check_notes'](sources, self.papers, self.guide)
        with self.assertRaisesRegex(ValueError, 'duplicate name or missing library entry'):
            check['check_notes'](self.sources, self.papers,
                                 self.guide + '\n## grid_tie\n')
