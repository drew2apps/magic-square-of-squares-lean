"""Written by an AI model, not read by a person.

M2_residual_pair.py: the pair (r, s) = (56, 5), square-type ratio (3111, 560), twice-square partner (3671, 2551).
Run from the repository root (after M2_inventory.py):

    python3 -I experiments/research-pairing/moonshot_m2_surfaces/M2_residual_pair.py > .../M2_residual_pair.txt

For every curve of the inventory (all 54 isomorphism classes over Q(T): the live routes, the dead routes, the even
quartics, E+, E-) at T = 56/5: PARI ellrank (effort 1) bounds [lo, hi] and the root number.  Claims checked: no
class has upper bound 0; every dead route class has a point of infinite order (returned by PARI and checked here
with ellisoncurve and ellorder, or the specialisation of the section z = 0); every live class has root number -1
and upper bound 1.  PARI's lower bound is printed but not relied on (without a point it assumes Sha[2^inf] finite).  Printed facts: bounds and root numbers only.
Needs cypari2.  Deterministic.  Under a minute.
"""
import sys
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from M2_lib import *  # noqa: E402,F401

R0, S0 = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (56, 5)
tab = json.loads((HERE / 'M2_inventory.json').read_text())
classes = {}
for name, row in tab.items():
    classes.setdefault(row['iso'], []).append(name)
m, n = R0 * R0 - S0 * S0, 2 * R0 * S0
print('# (r, s) = (%d, %d): square-type ratio (%d, %d), k = %d; twice-square partner (%d, %d)' % (R0, S0, max(m, n), min(m, n), R0 * R0 + S0 * S0, m + n, abs(m - n)))
assert (m + n) ** 2 + (m - n) ** 2 == 2 * (R0 * R0 + S0 * S0) ** 2
ok = True; nroute = 0; nzero = 0; nlo = 0; nlive_ok = 0
LIVE_REPS = ('sq:1356:+', 'sq:1356:-', 'sq:+14:+', 'sq:+23:-', 'tw:1235:0:-', 'tw:1235:inf:-', 'tw:1236:0:-', 'tw:1236:inf:-', 'tw:1356:0:-',
             'tw:+15:0:-', 'tw:+15:inf:-', 'tw:+16:0:-', 'tw:+16:inf:-', 'tw:+25:0:-', 'tw:+25:inf:-', 'tw:+26:0:-', 'tw:+26:inf:-')
pari.setrand(1)
for cid in sorted(classes):
    names = classes[cid]
    rep = names[0]
    E = pari.ellinit(numeric_model([pari(c) for c in tab[rep]['ai']], '%d/%d' % (R0, S0)))
    Em = pari.ellinit(pari.ellminimalmodel(E))
    rk = pari.ellrank(Em, 1)
    lo, hi = int(rk[0]), int(rk[1])
    # the points PARI returns: check each is on the curve and of infinite order (so "lo >= 1" is certified here)
    npt = 0
    for P in rk[3]:
        assert pari.ellisoncurve(Em, P)
        npt += pari.ellorder(Em, P) == 0
    cert_pts = npt
    w = int(pari.ellrootno(Em))
    is_route = any((not tab[x]['meta'].get('even')) and tab[x]['meta']['key'] not in ('E+', 'E-', 'Frey', 'Frey(-1)') for x in names)
    live = rep in LIVE_REPS
    nroute += is_route; nzero += hi == 0; nlo += (is_route and cert_pts >= 1)
    nlive_ok += (live and hi == 1 and w == -1)
    print('class %2d %-14s %-6s w = %+d  PARI bounds [%d, %d], s = %d, independent points of infinite order returned and checked: %d' % (
        cid, rep, 'live' if live else ('dead' if is_route else 'other'), w, lo, hi, int(rk[2]), cert_pts))
    if is_route and cert_pts < 1 and not live:
        # PARI found no point: use the known section z = 0 of a curve of the class (rational when d Q(0) is a square)
        cert = False
        for x in names:
            mt = tab[x]['meta']
            if mt['typ'] != 'tw':
                continue
            mm, nn = mn('tw')
            Q, rr = quartic(mm, nn, mt['key']); d = pari(mt['d'])
            q0 = d * pari.subst(Q, Z, 0)
            if not pari.issquare(q0):
                continue
            Y = pari('(x)->my(y);issquare(x,&y);y')(q0)
            ai, A = weier(Q, rr, d)
            t0 = '%d/%d' % (R0, S0)
            Ex = pari.ellinit(numeric_model(ai, t0))
            P = [subsT(-A / rr, t0), subsT(A * Y / rr ** 2, t0)]
            assert pari.ellisoncurve(Ex, P)
            if pari.ellorder(Ex, P) == 0:
                cert = True
                print('#   class %d: the section z = 0 of %s specialises to a point of infinite order: rank >= 1' % (cid, x))
                break
        if cert:
            nlo += 1
        else:
            ok = False
print('# classes: %d; classes containing a route: %d; classes with upper bound 0: %d' % (len(classes), nroute, nzero))
print('# dead route classes with a checked point of infinite order (PARI\'s, or the section z = 0): %d of %d' % (nlo, nroute - 17))
print('# live classes with root number -1 and upper bound 1 (2-Selmer rank 1 modulo torsion when s = 0; 3 with a pairing of rank 2 when s = 2): %d of 17' % nlive_ok)
print('#   (PARI returns the lower bound 1 for these without a point: that bound assumes that Sha[2^infinity] is finite;')
print('#    unconditionally: the rank is 1, or it is 0 and Sha contains Q_2/Z_2; in both cases no descent proves rank 0)')
print('# matches' if (ok and nzero == 0 and nlo == nroute - 17 and nlive_ok == 17) else '# DIFFERS')
