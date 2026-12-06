#!/usr/bin/env python3
"""Written by an AI model (h18, run 18), not read by a person.

The torsion step of the 60 census closures by "rank 0, PARI ellrank alone", without PARI: for every closing curve of
scripts/census/g1_full/closing_curves_192.tsv (72 curves), E(Q)_tors certified by scripts/census/g1_full/torsion_exact.py (the gcd B
of #E(F_p) over the good odd p < 1000 bounds the order; the torsion points exhibited exactly; a missing factor 2
excluded by the halving test modulo p), then global.py's own classify_t and analyse (compiled from global.py's source,
without its PARI function torsion_w) on every torsion point, with rank 0 taken as given (Magma, and L(E,1) > 0 where
rank0_lvalue.txt has it). This is census_lvalue_exact.torsion_step, imported unchanged, applied to these curves.
With rank 0, a pair closes when no torsion point gives a non-degenerate solution.

usage: python3 -I -B experiments/census/second_programs/rank0_torsion.py [--write] [--pari]
       (--pari: PARI's elltors on each curve as a check, not used; without --write the output is compared with
       rank0_torsion.txt)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'census', 'g1_full'))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'census', 'second_descent'))
import census_lvalue_exact as CLE   # noqa: E402
import torsion_exact as TE          # noqa: E402

OUT = os.path.join(HERE, 'rank0_torsion.txt')


def rows():
    out = []
    for l in open(os.path.join(ROOT, 'scripts', 'census', 'g1_full', 'closing_curves_192.tsv')):
        f = l.rstrip('\n').split('\t')
        if len(f) > 3 and f[3] == 'rank 0 (ellrank)':
            out.append(((int(f[1]), int(f[2])), f[5], tuple(int(x) for x in f[6].strip('[]').split(','))))
    return out


def report(pari):
    G = CLE.global_py()
    L = ['# Written by an AI model (h18, run 18), not read by a person. Output of rank0_torsion.py: the torsion step of',
         '# the 60 rank-0 closures by ellrank alone, without PARI (torsion_exact.py, then global.py\'s classify_t/analyse).']
    ok = 0; pairs = set(); allrows = rows()
    for pair, name, a in allrows:
        assert tuple(CLE.model(CLE.poly(pair[0], pair[1], name))) == a, ('model', pair, name)
        rec = CLE.torsion_step(pair, name, a, G)
        E = TE.Curve(a[1], a[3], a[4])
        L.append(CLE.torsion_line(rec, len(TE.good_odd_primes(E, 1000))))
        good = rec['cert']['ok'] and rec['closes'] and not rec['alert']
        if not good:
            L.append('  NOT CLOSED BY THE TORSION STEP')
        ok += good
        pairs.add(pair) if good else None
        if pari:
            import importlib
            GP = importlib.import_module('global')
            lo, hi, wsp, Tp = GP.torsion_w(CLE.poly(pair[0], pair[1], name))
            same = Tp == len(rec['T']) and sorted(wsp, key=str) == sorted(rec['ws'], key=str)
            print('  %s %s: PARI elltors (check, not used): #E(Q)_tors = %d, the same torsion w: %s' % (pair, name, Tp, same))
            assert same
    L.append('torsion step without PARI: %d of %d closing curves certified, no torsion point gives a solution; with rank 0, '
             'global.py\'s analyse closes %d of the %d pairs' % (ok, len(allrows), len(pairs), len({r[0] for r in allrows})))
    return '\n'.join(L) + '\n'


if __name__ == '__main__':
    text = report('--pari' in sys.argv)
    if '--write' in sys.argv:
        open(OUT, 'w').write(text)
    elif open(OUT).read() != text:
        sys.exit('rank0_torsion: the output differs from rank0_torsion.txt')
    print('rank0_torsion: OK (' + text.split('\n')[-2] + ')')
