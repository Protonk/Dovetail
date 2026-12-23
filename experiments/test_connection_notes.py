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
                         ('#replay) ·', '#replay)\n    Extra conclusion. ·')]:
            bad = self.papers.copy()
            bad['which-ten'] = bad['which-ten'].replace(old, new)
            self.assertNotEqual(self.papers, bad)
            with self.assertRaises(ValueError, msg=old):
                check['check_notes'](self.sources, bad, self.guide)

    def test_landings(self):
        for old, new in [('#start-at-the-other-end)', '#how-deep)'),
                         ('Other End p.1]', 'Other End p.9]'),
                         (' · [Other End p.1]', '\n\n[Other End p.1]')]:
            bad = self.papers.copy()
            bad['which-ten'] = bad['which-ten'].replace(old, new, 1)
            self.assertNotEqual(self.papers, bad)
            with self.assertRaises(ValueError):
                check['check_notes'](self.sources, bad, self.guide)
        for extra in ('Ask *Which Ten?*', '[another proof](which-ten.pdf#page=99)',
                       '[a route](../Dovetail/Connections.md#replay)',
                       '[a route](lift-the-string.pdf#page=1)', 'See May I Lift the String?'):
            bad = self.papers.copy()
            bad['how-deep'] += '\n\n' + extra
            with self.assertRaisesRegex(ValueError, 'companion reference'):
                check['check_notes'](self.sources, bad, self.guide)

    def test_return_trips(self):
        links = check['passages'](self.papers, check['ROUTES'].read_text())
        fourth = 'lift-the-string'
        for paper in check['PAPERS'][:-1]:
            for start, end in ((paper, fourth), (fourth, paper)):
                self.assertTrue(any(start == origin and f"/{end}.md#" in destinations
                                    for (origin, _), destinations in links.values()))
        changed = self.papers.copy()
        changed[fourth] = changed[fourth].replace("## 3. Six from three marks", "## Changed")
        with self.assertRaises(ValueError):
            check['check_notes'](self.sources, changed, self.guide)

    def test_commission(self):
        self.check_section(('StringCuts', 'Commission', 'RunMarks'),
                           [(104, 107), (35, 38), (43, 47), (15, 21)])

    def test_turnpike(self):
        self.check_section([m for m in self.sources if m.startswith('Turnpike')],
                           [(108, 109), (39, 40), (48, 50), (22, 24)])

    def test_cuts(self):
        self.check_section(['StepResponse', 'CutWager', 'CutScale', 'CutString'],
                           [(110, 112), (41, 43), (51, 55), (25, 27)])

    def test_near(self):
        self.check_section(['Near'], [(113, 119), (44, 48), (56, 61), (28, 32)])

    def test_again(self):
        self.check_section(['Again'], [(120, 123), (49, 52), (62, 65), (33, 36)])
        self.check_tour('Again')

    def test_log_audit(self):
        self.assertNotIn('Classical_Prop.classic', check['REAL_AXIOMS'])
        self.assertNotIn('ClassicalDedekindReals.sig_not_dec', check['REAL_AXIOMS'])
        with self.assertRaises(ValueError):
            check['check_log_assumptions']("Axioms:\nClassical_Prop.classic : X\nExtra : Y")
        with self.assertRaises(ValueError):
            check['check_log_assumptions']("")

    def test_seam(self):
        self.check_section(['Seam'], [(124, 127), (53, 56), (66, 69), (37, 40)])
        self.check_tour('Seam')

    def test_exact(self):
        self.check_section(['Exact'], [(128, 131), (57, 60), (70, 75), (41, 44)])
        self.check_tour('Exact')

    def check_tour(self, module):
        # One incoming link per page could still leave two disconnected tours.
        links = check['passages'](self.papers, check['ROUTES'].read_text())
        pages = dict(links[tag] for _, tag in check['NOTE'].findall(self.sources[module]))
        headings = {p: check['headings'](text) for p, text in self.papers.items()}
        anchors = {(p, n): f'/{p}.md#{headings[p][n-1]})' for p, n in pages}
        moves = {start: {end for end, url in anchors.items() if url in note}
                 for start, note in pages.items()}
        for start in pages:
            seen, pending = set(), {start}
            while pending:
                here = pending.pop()
                seen.add(here)
                pending.update(moves[here] - seen)
            self.assertEqual(seen, set(pages), start)

    def check_section(self, modules, ranges):
        links = check['passages'](self.papers, check['ROUTES'].read_text())
        names = {tag for module in modules
                 for _, tag in check['NOTE'].findall(self.sources[module])}
        starts = set()
        for tag in names:
            start, destinations = links[tag]
            starts.add(start)
            self.assertEqual([p for p in self.papers if f'/{p}.md#' in destinations],
                             [p for p in self.papers if p != start[0]])
        self.assertEqual(starts, {(p, n) for p, (a, b) in zip(
            self.papers, ranges) for n in range(a, b+1)})
        for p, n in starts:
            anchor = check['headings'](self.papers[p])[n-1]
            self.assertTrue(any(f'/{p}.md#{anchor})' in links[tag][1] for tag in names),
                            f'no incoming footnote for {p} p.{n}')

    def test_stale_pages(self):
        routes = check['ROUTES'].read_text()
        first = next(line for line in routes.splitlines() if line.startswith('replay '))
        for fields in ('*1 1 999', '*2 1 18', '*1 - -', '1 1 18', '*1 *1 18'):
            with self.assertRaises(ValueError):
                check['check_notes'](self.sources, self.papers, self.guide,
                                     routes.replace(first, 'replay '+fields))
        changed = self.papers.copy()
        changed['how-deep'] = changed['how-deep'].replace('## 17. Which way did I go?',
                                                          '## 17. Another heading')
        with self.assertRaises(ValueError):
            check['check_notes'](self.sources, changed, self.guide)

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
