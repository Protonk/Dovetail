"""Controls for reports/one. Long numerical replay is a separate command."""
from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from math import isqrt
from pathlib import Path
from shutil import which
from tempfile import TemporaryDirectory
from unittest import TestCase, skipUnless

from charles import trace_lines
from test_twist_graphs import doubles
from twist_directions import dot
import one_grid as m
import one_pair as g
import one_search as find


HERE = Path(__file__).resolve().parents[1]/"reports/one"


class Pair(TestCase):
    def test_replay(self):
        with redirect_stdout(StringIO()) as out:
            g.run()
        self.assertEqual(out.getvalue(),(HERE/"pair.txt").read_text())
        with redirect_stdout(StringIO()) as out:
            for d,pp in find.candidates(100000):
                print(d,*pp)
        self.assertEqual(out.getvalue(),(HERE/"candidates.txt").read_text())

    def test_roots(self):
        for d in g.OLD+tuple(g.SLOPES):
            for p in g.factors(d):
                for i in g.BASIS+(g.U,g.V,g.U^g.V):
                    self.assertEqual([g.root(i,p)],[x for x in range(p)
                                     if g.w.poly(g.quartic(i),x)%p==0])
        with self.assertRaises(AssertionError):
            g.root(13,17)
        self.assertEqual(g.linear_roots(g.w.H,17),None)
        self.assertEqual(g.linear_roots(g.w.H,5),(1,))

    def test_lost_unit(self):
        self.assertEqual(g.line(13,11),(6,1))
        self.assertEqual(g.norm(13,6,1),34**2)
        self.assertEqual(g.line(11,13),(-7,1))
        self.assertEqual(g.norm(11,-7,1),37**2)
        self.assertEqual((-7-g.root(11,37))%37,0)
        self.assertEqual(g.unit(11,13,37),(2,30111,-22))
        self.assertEqual(g.sign(11,13,(37,61)),g.sign(13,11,(37,61)))
        self.assertEqual(g.sign(11,13,(37,)),-1)
        self.assertEqual(g.sign(11,13,(37,61)),1)
        # Individual prime factors need not give symmetric signs.
        self.assertNotEqual(g.sign(13,11,(3,)),g.sign(11,13,(3,)))
        self.assertEqual(g.sign(13,11,(3,67)),g.sign(11,13,(3,67)))

    def test_rational_evidence(self):
        for d,record in g.SLOPES.items():
            self.assertEqual(g.comparison(d)[0],0)
            self.assertEqual(g.table(tuple(g.factors(d)))[1],tuple(range(16)))
            self.assertEqual(len({g.local(i,17) for i in g.span(record)}),4)
            self.assertTrue(record.items()<=find.box(d,24).items())
            for i,t in record.items():
                x,y,e = g.twist_point(d,i,t)
                with self.assertRaises(AssertionError):
                    g.twist_point(d,i,(t[0],t[1],t[2]+1))
                for p in g.SITES:
                    self.assertEqual(e%p==0 or x*pow(e*e,-1,p)%p in doubles(d,p),
                                     not any(g.local(i,p)))
        self.assertEqual(g.silent(g.span(g.SLOPES[118081])),[5])
        self.assertEqual(g.silent(g.span(g.SLOPES[132697])),[113])
        self.assertFalse(g.silent(g.span(g.SLOPES[341929])))
        self.assertEqual(g.span(g.SLOPES[23689]),tuple(range(16)))
        self.assertTrue(all(g.w.symbol(118081*341929,p)==1 for p in g.SITES))

    def test_first_drop(self):
        # Every alternating matrix on four bits. Require a radical filling 17.
        admitted = 0
        for pattern in range(64):
            rows = [0]*4
            for k,(i,j) in enumerate(g.PAIRS):
                if (pattern>>k)&1:
                    rows[i.bit_length()-1] ^= j
                    rows[j.bit_length()-1] ^= i
            def row(x):
                return sum(i*dot(r,x) for i,r in zip(g.BASIS,rows))
            rad = [x for x in range(16) if not row(x)]
            if len({g.local(i,17) for i in rad})<4:
                continue
            admitted += 1
            self.assertEqual(bool(pattern),bool(dot(g.U,row(g.V))))
            if pattern:
                self.assertEqual(len(rad),4)
                p, = g.silent(rad)
                self.assertEqual(g.rows(p)[0][1],row(g.V))
        self.assertEqual(admitted,17)
        # Dropping the rational premise permits a nonzero pairing missing U,V.
        entries,rad,vrow = g.table((409,))
        self.assertNotEqual(entries,"000000")
        self.assertEqual(vrow,0)
        self.assertEqual(rad,(0,6,11,13))


class Grid(TestCase):
    def test_bounds_record(self):
        r = (HERE/"intervals.txt").read_text()
        self.assertTrue(r.startswith((HERE/"first-grid.txt").read_text()))
        cases = [s.split() for s in r.splitlines() if s.split()[1].isdigit()]
        self.assertEqual([int(z[0]) for z in cases],[23689,118081,132697,23689])
        for z in cases:
            self.assertEqual(int(z[-2][1:-1])<0,z[0]=="23689")
            self.assertGreater(int(z[-1][:-1]),0)
        for d in m.CASES:
            nodes = m.nodes(d,m.LIMIT)
            self.assertEqual(len(nodes),168)
            self.assertGreater(nodes[-1][3],100*m.S)
        with self.assertRaises(AssertionError):
            m.nodes(341929,m.LIMIT)

    @skipUnless(which("cc"),"optional C checks")
    def test_blocks(self):
        limit = 4*m.BLOCK
        direct = trace_lines(limit)
        traces = ("\n".join(direct)+"\n").encode()
        d = 118081
        with TemporaryDirectory() as folder:
            if which("pkg-config"):
                import subprocess
                if subprocess.run(["pkg-config","--exists","gmp"]).returncode==0:
                    self.assertEqual(subprocess.check_output(
                        [m.build(folder,"one_traces"),str(limit)]),traces)
            grid = [(2*limit,m.G*3//4),(123,m.G//2),(1,0)]
            blocks,values = m.compute(m.build(folder,"long_grid"),traces,d,grid,limit)
        head = m.exact_head(traces)
        # Independent small rational evaluation includes both coefficient signs.
        for (n,q),val in zip(grid,values):
            r = Fraction(q,m.G)
            poly = 0
            for j in range(min(n,500),0,-1):
                poly = r*(poly+g.w.symbol(j,d)*head[j])
            self.assertLess(abs(poly-Fraction(val,m.F)),1/((1-r)*m.F)+Fraction(1,10**40))
        # Independent sieve in the first block. All composites are retained.
        primes = bytearray([1])*(limit+m.BLOCK+1)
        for p in range(2,isqrt(len(primes)-1)+1):
            if primes[p]:
                for i in range(p*p,len(primes),p):
                    primes[i] = 0
        self.assertEqual(blocks[0],sum(isqrt(4*p) for p in range(limit+1,len(primes)) if primes[p]))
        self.assertGreater(blocks[0],0)
