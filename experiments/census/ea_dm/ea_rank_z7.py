#!/usr/bin/env python3
"""A second program for the rank step of ea_dm.py: review z7's own complete 2-descent and Cassels-Tate pairing
(reviews/checks/z7/my2desc.py, ct_mine.py; written there from z7's derivation, not from rank_second.py's code)
on E_a at (223,167), (609,200), (809,409), with the images of E[2] and of the point G of ea_dm_hints.json.
EXPERIMENT, written by an AI model (Claude, builder b2, run 13, 28 November 2026 UTC); not read by a person.
A cross-check: ct_mine evaluates the real place with mpmath (its header: "a cross-check, not a certificate").

    python3 -I ea_rank_z7.py         prints, and compares with ea_rank_z7.txt (--write rewrites it)
"""
import os, sys, io, json, contextlib
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
Z7 = os.path.join(HERE, '..', '..', '..', 'reviews', 'checks', 'z7')
sys.path.insert(0, Z7)
import ct_mine as C
HINTS = json.load(open(os.path.join(HERE, 'ea_dm_hints.json')))
OUT = []
def say(s): OUT.append(s); print(s, flush=True)
say('ea_rank_z7.py: z7\'s Sel^2 and Cassels-Tate pairing (reviews/checks/z7/ct_mine.py) on E_a. Written by an AI model (b2); not read by a person.')
for m, n in [(223, 167), (609, 200), (809, 409)]:
    S = m * m + n * n; c = 2 * S * m * m * n * n
    es = (-c, -2 * S * m ** 4, -2 * S * n ** 4)
    G = [Fr(v) for v in HINTS['%d,%d' % (m, n)]['G']]
    assert G[1] ** 2 == (G[0] - es[0]) * (G[0] - es[1]) * (G[0] - es[2]), 'G not on E_a'
    for seed in (1, 2):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            r = C.analyse(es, seed=seed, xs=[G[0]], label='(%d,%d) seed %d:' % (m, n, seed), show_matrix=False)
        say(buf.getvalue().strip())
        assert r['bound'] == 1 and r['img'] - 2 == 1, 'rank 1 not confirmed by the second program'
say('rank E_a(Q) = 1 at the three ratios by the second program as well')
txt = '\n'.join(OUT) + '\n'
f = os.path.join(HERE, 'ea_rank_z7.txt')
if '--write' in sys.argv: open(f, 'w').write(txt)
elif os.path.exists(f): print('# matches' if open(f).read() == txt else '# DIFFERS')
