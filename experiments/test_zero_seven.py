"""Test the switch of observer independently of the full-list optimum."""
from contextlib import redirect_stdout
from io import StringIO
import unittest

from zero_editor import HERE, Board, intervals, vectors
from zero_seven import MENU, GIVEN, choices, experiment, messages, passes, price_source, run


class Seven(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.five, cls.answers, cls.rows, cls.first = experiment()
        cls.a, cls.b = cls.answers[()]

    def test_counts_before_the_values(self):
        self.assertEqual(len(self.five), 5)
        self.assertEqual(tuple(v for v, _, remaining in self.first if remaining >= 0),
                         (self.a, self.b))
        counts = lambda vs: {(6-v[2], 8-v[3]) for v in vs}
        self.assertEqual(counts(self.five), {(10,13), (10,12), (9,12)})
        self.assertEqual(counts(self.answers[()]), {(10,13), (9,12)})
        for j in [2, 3]:
            self.assertEqual([v for v in self.answers[()] if v[j] == self.a[j]], [self.a])
        # 5 alone would fail one line earlier.
        self.assertEqual(sum(v[2] == self.a[2] for v in self.five), 3)

    def test_all_receipts(self):
        self.assertEqual(len(self.rows), 98)
        self.assertEqual(len(self.answers), 128)
        self.assertTrue(all(len(r) == 9 and min(r) >= 0 for r in self.rows))
        for keep, answer in self.answers.items():
            via_prices = tuple(v for i,v in enumerate((self.a,self.b))
                               if all(passes(r,i,keep) for r in self.rows))
            self.assertEqual(via_prices, answer)
            self.assertEqual(all(passes(r,1,keep) for r in (self.rows[80],self.rows[25])),
                             self.b in answer)
        self.assertEqual([s for s,r in self.answers.items() if len(r)>1],
                         [(), (39,), (44,)])
        self.assertEqual(self.answers[(39,44)], (self.a,))
        self.assertEqual(self.answers[(39,)], self.answers[()])
        self.assertNotEqual(self.answers[(39,44)], self.answers[(44,)])
        for i,tests in [(38,[80]), (40,[25,44]), (39,[])]:
            self.assertEqual([j for j,r in enumerate(self.rows) if not passes(r,1,(i,))],tests)
        self.assertTrue(passes((12, 7, 7), 1, (38,)))  # equality passes

    def test_all_cuts(self):
        for cut,n in enumerate([1,2,3,3,3,3,3,2],37):
            classes = messages(self.answers,cut)
            self.assertEqual(len(classes), n)
            for history_set in classes.values():
                self.assertTrue(history_set)
            if 39 <= cut <= 43:
                self.assertEqual(sorted(map(len,classes.values())), [1,1,2**(cut-37)-2])
                for l in choices(MENU[:cut-37]):
                    sent = 'black' if set(l)-{39} else 'grey' if 39 in l else 'white'
                    for r in choices(MENU[cut-37:]):
                        single = (sent == 'black' or bool(set(r)-{44}) or
                                  (sent == 'grey' and 44 in r))
                        self.assertEqual(single, self.answers[l+r] == (self.a,))

    def test_original_observations_only_once(self):
        b = Board()
        s = intervals()
        with self.assertRaises(ValueError):
            b.bounds(s[:37]+(s[38],s[38]))
        # Omitting 37 and adding 38 does not give a singleton.
        self.assertEqual(len(list(vectors(b.groups(b.bounds(s[:36]+(s[37],)),GIVEN)))),4)

    def test_check_client_and_replay(self):
        s = (HERE.parents[1]/'clients/SevenSlips.v').read_text()
        self.assertIn(price_source(self.rows),s)
        log = StringIO()
        with redirect_stdout(log):
            run()
        self.assertEqual(log.getvalue(), (HERE/'seven.txt').read_text())
        p = HERE.parents[1]/'paper'
        for name in ('which-ten', 'start-at-the-other-end', 'how-deep'):
            body = (p/(name+'.md')).read_text()
            self.assertIn('61052504461', body)
            self.assertIn('55788433282', body)
        for name in ('start-at-the-other-end', 'how-deep'):
            body = (p/(name+'.md')).read_text()
            for i in (38,39,44):
                self.assertIn(f'| {i} | {self.rows[80][i-36]} | {self.rows[25][i-36]} |',
                              body.replace('| Line ', '| ').replace(' costs |',' |'))


if __name__ == "__main__":
    unittest.main()
