#!/usr/bin/env python3
"""Written by an AI model (x9k, run 18), not read by a person.
The torsion step of global.py's rank-0 quotient closure for the two rank-0 curves behind (6557,324) and (6881,6233):
global.py's own torsion_w (PARI elltors) and classify_t (exact), as global.analyse uses them; given rank 0, the curve
closes the pair iff no torsion point gives a SOLUTION.  Writes torsion_check.txt (needs cypari2; a few seconds).
usage: python3 -I -B torsion_check.py [--write]"""
import os, sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get('MSS_REPO', os.path.abspath(os.path.join(HERE, '..', '..', '..')))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'census', 'g1_full'))
spec = importlib.util.spec_from_file_location('global_py', os.path.join(ROOT, 'scripts', 'census', 'g1_full', 'global.py'))
G = importlib.util.module_from_spec(spec); spec.loader.exec_module(G)
out = ['# Written by an AI model (x9k, run 18), not read by a person. torsion_check.py: global.py torsion_w + classify_t']
for (m, n), name, cid in (((6557, 324), 'w*f0*f8', 1470), ((6881, 6233), 'w*K', 1548)):
    lo, hi, ws, T = G.torsion_w(G.curves(m, n)[name])
    verdicts = set(); ts = []
    for w in ws:
        if w is None: verdicts.add('degenerate'); ts.append('inf'); continue
        if w < 0 or not G.issq(w): continue
        t = G.sqrt_fr(w)
        for tt in {t, -t}: verdicts.add(G.classify_t(m, n, tt)); ts.append(str(tt))
    out.append('curve %d (%d,%d) %s: torsion order %s, w-values %s, rational t %s, verdicts %s -> %s' % (
        cid, m, n, name, T, [str(w) for w in ws], sorted(set(ts)), sorted(verdicts),
        'closes given rank 0' if 'SOLUTION' not in verdicts else 'SOLUTION'))
txt = '\n'.join(out) + '\n'
print(txt, end='')
f = os.path.join(HERE, 'torsion_check.txt')
if '--write' in sys.argv: open(f, 'w').write(txt)
elif os.path.exists(f): assert open(f).read() == txt, 'differs from torsion_check.txt'
