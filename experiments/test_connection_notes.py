"""Printing a connection requires a reviewed claim and a checked theorem."""
from pathlib import Path
import runpy
import shutil
import subprocess
import tempfile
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

    def test_proposition_and_context(self):
        original = self.sources['Exact']
        start = original.index('Theorem exact_nine')
        end = original.index('Qed.', start) + 4
        # Preserve the comment, name, and line numbers of all the other proofs.
        replacement = 'Theorem exact_nine : True. Proof. exact I. Qed.'
        replacement += '\n' * original[start:end].count('\n')
        sources = dict(self.sources, Exact=original[:start]+replacement+original[end:])
        with self.assertRaisesRegex(ValueError, 'exact_nine: changed statement'):
            check['check_notes'](sources, self.papers, self.guide)
        with self.assertRaisesRegex(ValueError, 'exact_nine: changed guide'):
            check['check_notes'](self.sources, self.papers,
                                 self.guide.replace('404262504570', '0'))
        text = self.papers['which-ten']
        moved = text.replace('balances and $l$ for the lower mass left.[^exact_nine]',
                             'balances and $l$ for the lower mass left.')
        moved = moved.replace('The total mass comes from the conductor alone.',
                              'The total mass comes from the conductor alone.[^exact_nine]')
        with self.assertRaisesRegex(ValueError, 'exact_nine: changed paragraph'):
            check['check_notes'](self.sources, {**self.papers, 'which-ten': moved}, self.guide)

    def test_index(self):
        index = "DIGEST hash\nFLeft\ndef 12:12 <> f\n"
        self.assertEqual(check['declarations']("Left", index), {"Left.f": 12})
        self.assertEqual(check['declarations']("Right", index.replace("Left", "Right")),
                         {"Right.f": 12})
        for bad in ("def 26:26 <> f", "ax 58:58 <> h", "new 32:32 <> g", "malformed"):
            with self.assertRaises(ValueError):
                check['declarations']("Left", index+bad)
        with self.assertRaises(ValueError):
            check['declarations']("Right", index)

    @unittest.skipUnless(shutil.which("rocq"), "the offline suite supplies Rocq")
    def test_compiler_names_and_section_hypotheses(self):
        with tempfile.TemporaryDirectory() as temp:
            work = Path(temp)
            (work/'Dovetail').mkdir()
            path = work/'Dovetail/Example.v'
            source = """
Module Left. Definition f := 1. End Left.
Module Right. Definition f := 2. End Right.
  Inductive verdict := yes | no.
  Theorem a' : True. Proof. exact I. Qed.
Section Inside.
  Variable n : nat.
  Hypothesis h : n = 0.
  Theorem same : n = 0. Proof. exact h. Qed.
End Inside.
"""
            digests = []
            for code in (source, source.replace('Variable n : nat.', 'Variable n : N.')
                         .replace('Module Left.', 'From Stdlib Require Import NArith.\n'
                                  'Open Scope N_scope.\nModule Left.')):
                path.write_text(code)
                check['run'](work, "compile", "-q", *check['FLAGS'], "Dovetail/Example.v")
                names = check['declarations']("Dovetail.Example", path.with_suffix(".glob").read_text())
                for name in ("Left.f", "Right.f", "verdict", "yes", "no", "a'", "same"):
                    self.assertIn("Dovetail.Example."+name, names)
                self.assertNotIn("Dovetail.Example.a", names)
                statements = {"same": {"module": "Example"}}
                check['audit'](work, ["Dovetail.Example"], names, statements)
                digests.append(statements['same']['type_sha256'])
            self.assertNotEqual(*digests)

    def test_registration(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for folder, modules in (('Dovetail', check['MODULES']+check['LIBRARIES']),
                                    ('clients', check['CLIENTS'])):
                (root/folder).mkdir()
                for name in modules:
                    (root/folder/f"{name}.v").touch()
            check['registration'](root)
            for name in ('Dovetail/Fresh.v', 'clients/Other/Fresh.v'):
                path = root/name
                path.parent.mkdir(exist_ok=True)
                path.write_text("invalid file")
                with self.assertRaisesRegex(ValueError, "unregistered .*Fresh"):
                    check['registration'](root)
                path.unlink()
            (root/'clients/SeamLog.v').unlink()
            with self.assertRaisesRegex(ValueError, "missing .*SeamLog"):
                check['registration'](root)

    def test_guest(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)/"Guest.v"
            path.write_text("Theorem scratch : False. Admitted.\nPrint Assumptions scratch.")
            result = subprocess.run([ROOT/'scripts/connections', '--paper', '--use', path],
                                    capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('unchecked declaration in Reader', result.stderr)

    def test_assumptions(self):
        for output in ("Axioms:\n    Example.extra : True", "Axioms:",
                       "Axioms:\nClassical_Prop.classic : X\n    Example.extra : True",
                       "Axioms:\n    unexpected format", "Closed under the global context\nextra"):
            with self.assertRaises(ValueError):
                check["assumptions"]("test", output)
            with self.assertRaises(ValueError):
                check["check_log_assumptions"](output)
        with self.assertRaises(ValueError):
            check["assumptions"]("test", "Axioms:\nClassical_Prop.classic : X")
        self.assertEqual(check["assumptions"]("test", "Closed under the global context"), set())

    @unittest.skipUnless(shutil.which("rocq"), "the offline suite supplies Rocq")
    def test_guest_importing_an_unapproved_dependency(self):
        with tempfile.TemporaryDirectory() as temp:
            work = Path(temp)
            (work/'Dovetail').mkdir()
            (work/'Reader.v').write_text("From Stdlib Require Import Classical_Prop.\n"
                                         "  Definition scratch := classic.\n")
            check['run'](work, "compile", "-q", *check['FLAGS'], "Reader.v")
            names = check['declarations']("Reader", (work/'Reader.glob').read_text())
            with self.assertRaisesRegex(ValueError, "Reader.scratch"):
                check['audit'](work, ["Reader"], names, {})

    def test_kernel_context(self):
        output = """CONTEXT SUMMARY
===============
* Theory: Set is predicative
* Theory: Rewrite rules are not allowed
* Axioms:
    Stdlib.Logic.Classical_Prop.classic
    Stdlib.Reals.ClassicalDedekindReals.sig_not_dec
    Stdlib.Reals.ClassicalDedekindReals.sig_forall_dec
    Stdlib.Logic.FunctionalExtensionality.functional_extensionality_dep
* Constants/Inductives relying on type-in-type: <none>
* Constants/Inductives relying on unsafe (co)fixpoints: <none>
* Inductives whose positivity is assumed: <none>
* Inductives relying on indices not mattering:
    Corelib.Init.Logic.eq
    Corelib.Init.Datatypes.eq_true
    Stdlib.Logic.EqdepFacts.eq_dep
    Stdlib.btauto.Algebra.null
"""
        check['check_context'](output)
        for bad in ("", output.replace("Axioms:", "Axioms:\n    Reader.scratch"),
                    output.replace("<none>", "Reader.unsafe"), output + "Reader.unknown"):
            with self.assertRaises(ValueError):
                check['check_context'](bad)

    def test_unchecked_new_module(self):
        sources = dict(self.sources)
        sources['Gaps'] += '\nAxiom hidden : False.'
        with self.assertRaisesRegex(ValueError, 'unchecked declaration in Gaps'):
            check['preflight'](sources)

    def test_malformed_note_and_duplicate_guide(self):
        sources = dict(self.sources)
        sources['Reflection'] = sources['Reflection'].replace(
            'Theorem grid_tie', 'Lemma grid_tie')
        with self.assertRaisesRegex(ValueError, 'malformed printed note'):
            check['check_notes'](sources, self.papers, self.guide)
        with self.assertRaisesRegex(ValueError, 'duplicate name or missing library entry'):
            check['check_notes'](self.sources, self.papers,
                                 self.guide + '\n## grid_tie\n')
