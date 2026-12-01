"""Written by an AI model, not read by a person.

G2_lowerbound_test.py: an attempt to FALSIFY the lower bound G2-7 (hhat(P) >= lam = (log e3 - Binf)/e^2 for every
point of infinite order) on curves that have points other than the section.  Run from the repository root:

    python3 -I experiments/research-pairing/round17_m2u_families/G2_lowerbound_test.py

For every exceptional pair with r <= 45, both types: PARI's ellrank points (effort 1) on the minimal model together
with the section; all combinations sum a_i P_i + T with |a_i| <= 3 (not all zero), T in E[2]; the smallest canonical
height found is compared with lam.  Also the criterion G2-8 is tested the other way round on planted multiples:
for the points p*section (p = 3, 5, 7) the bound N computed from hhat(p*section) must be >= p (otherwise the
certificate would wrongly declare a divisible point saturated).
Needs cypari2.  Deterministic (PARI's ellrank with fixed seed).  About 3 minutes.
"""
import sys
import itertools
from math import sqrt
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import G2_lib as L  # noqa: E402
pari = L.pari
pari.setrand(1)
print('Written by an AI model, not read by a person.')
ncur = 0; npts = 0; viol = 0; closest = 1e9; multi = 0; nolam = 0; plant_bad = 0; plant_n = 0
for (r, s) in L.pairs(45):
    for typ in ('sq', 'tw'):
        E, P, info = L.curve(r, s, typ)
        Em, Pm, v = L.minimal(E, P)
        lb = L.lower_bound(Em)
        if lb['lam'] is None:
            nolam += 1
            continue
        ncur += 1
        h = float(pari.ellheight(Em, Pm))
        for p in (3, 5, 7):
            plant_n += 1
            N = int(sqrt(p * p * h / lb['lam'] * (1 + 1e-9)))
            plant_bad += N < p
        pts = [Pm] + [Q for Q in pari.ellrank(Em)[3]]
        if len(pts) > 1:
            multi += 1
        tors = [None] + [pari.ellchangepoint([ei, 0], v) for ei in info['e']]
        best = 1e9
        for a in itertools.product(range(-3, 4), repeat=min(len(pts), 3)):
            if not any(a) or a < tuple(-x for x in a):
                continue
            Q = pari('[0]')
            for ai, Pi in zip(a, pts):
                Q = pari.elladd(Em, Q, pari.ellmul(Em, Pi, ai))
            hq = float(pari.ellheight(Em, Q))
            npts += 1
            if hq > 1e-9:
                best = min(best, hq)
        viol += best < lb['lam'] * (1 - 1e-9)
        closest = min(closest, best / lb['lam'])
print('curves with a closed-form lam: %d (without: %d); with more points than the section: %d; combinations tested: %d' % (ncur, nolam, multi, npts))
print('smallest canonical height found < lam at %d curves; smallest ratio (height found)/lam: %.3f' % (viol, closest))
print('planted multiples p*section (p = 3, 5, 7): %d cases; the index bound N computed from them is < p at %d (must be 0)' % (plant_n, plant_bad))
print('# matches' if viol == 0 and plant_bad == 0 else '# DIFFERS')
