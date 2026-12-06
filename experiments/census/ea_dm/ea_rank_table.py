#!/usr/bin/env python3
"""Exact rank bounds of E_a at the nine open ratios of the census and at their partners.
EXPERIMENT, written by an AI model (Claude, builder b2, run 13, 28 November 2026 UTC); not read by a person.
Not counted.

    python3 -I ea_rank_table.py            prints the table and compares it with ea_rank_table.txt (--write rewrites it)

E_a: Y^2 = (X + 2Sm^2n^2)(X + 2Sm^4)(X + 2Sn^4), S = m^2 + n^2 (ea_dm.py, (1)).  For each curve:
  torsion E_a[2] exactly (gcd of point counts, ea_dm.torsion);
  upper bound: dim Sel^2 - 2 - rank of the Cassels-Tate pairing on Sel^2 (rank_second.full_selmer2, DFull.pairing; the
  pairing checked symmetric and alternating);
  lower bound: points found by PARI's ellrank (a finder), checked on the curve; their Kummer images together with those
  of E[2] span a space of dimension r + 2 inside Sel^2, so rank >= r (E(Q)/2E(Q) has dimension rank + 2 because the
  torsion is E[2]).
Only where upper = lower = 1 does ea_dm.py's Demjanenko-Manin step apply."""
import os, sys, io, random, contextlib
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
with contextlib.redirect_stdout(io.StringIO()):
    import ea_dm as D
RS = D.RS
OPEN = [(195, 28), (223, 167), (440, 279), (609, 200), (627, 364), (719, 161), (809, 409), (861, 620), (991, 263)]
def partner(m, n):
    a, b = m + n, m - n
    while a % 2 == 0 and b % 2 == 0: a //= 2; b //= 2
    return (a, b)
OUT = []
def say(s): OUT.append(s); print(s, flush=True)
say('ea_rank_table.py: exact rank bounds of E_a at the nine open ratios and their partners. Written by an AI model (b2); not read by a person.')
seen = []
for mn in OPEN:
    for x in (mn, partner(*mn)):
        if x not in seen: seen.append(x)
P = D.pari()
for m, n in seen:
    M = D.model(m, n); E = M['E']; es = M['es']
    tors, nq = D.torsion(M)
    bad, loc, sel, kum, enc, places = RS.full_selmer2(es, random.Random(1))
    selv = [D.gvec(a, bad) for a in sel]
    Ds = [RS.DFull(es, a) for a in sel]
    Mx = [[Ds[i].pairing(b)[0] for b in sel] for i in range(len(sel))]
    for i in range(len(sel)):
        assert Mx[i][i] == 1
        for j in range(len(sel)): assert Mx[i][j] == Mx[j][i]
    rho = len(RS.f2_span([sum((0 if v == 1 else 1) << j for j, v in enumerate(rw)) for rw in Mx]))
    Ep = P.ellinit([0, E.a2, 0, E.a4, E.a6])
    pts = [(D.fr(p[0], P), D.fr(p[1], P)) for p in P.ellrank(Ep, 2)[3]]
    for p in pts: assert E.on(p), 'a hint point is not on the curve'
    imgv = [D.gvec(kum(p[0]), bad) for p in pts] + [D.gvec(kum(es[0]), bad), D.gvec(kum(es[1]), bad)]
    assert len(RS.f2_span(selv + imgv)) == len(sel), 'a point image outside Sel^2'
    lo = len(RS.f2_span(imgv)) - 2; up = len(sel) - 2 - rho
    tag = 'open' if (m, n) in OPEN else 'partner of an open ratio'
    say('(%d,%d) [%s]: torsion Z/2 x Z/2; dim Sel^2 = %d, pairing rank %d => %d <= rank E_a(Q) <= %d%s'
        % (m, n, tag, len(sel), rho, lo, up, '   <- rank 1: Demjanenko-Manin applies (ea_dm.py)' if lo == up == 1 else ''))
txt = '\n'.join(OUT) + '\n'
f = os.path.join(HERE, 'ea_rank_table.txt')
if '--write' in sys.argv: open(f, 'w').write(txt)
elif os.path.exists(f): print('# matches' if open(f).read() == txt else '# DIFFERS')
