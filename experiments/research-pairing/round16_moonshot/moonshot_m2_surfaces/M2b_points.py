"""Written by an AI model, not read by a person.

M2b_points.py (follow-up, precondition 0(ii)): points of infinite order on the 17 live curves at (r, s) = (56, 5).
Run from the repository root (after M2_inventory.py):

    python3 -I experiments/research-pairing/moonshot_m2_surfaces/M2b_points.py [BUDGET seconds, default 1500]

For each live curve: the torsion subgroup, the number of digits of the conductor, PARI's proved upper bound.
Search: ellrank with effort 8, 12, 16 (each call limited to 150 s by an alarm; the outer loop is over the effort,
so every curve is tried at effort 8 before any at 12), and ellheegner (limit 300 s) on the curves whose conductor
has at most 13 digits.  The search stops when BUDGET seconds have passed.  A point is accepted when ellisoncurve
holds and ellorder is 0.  For an accepted point P: 2-saturation (P + T is not twice a rational point for any
torsion point T, by ellisdivisible), so that with the upper bound 1 the group E(Q) is torsion x Z and P is an odd
multiple of a generator.  The canonical height of P is written to M2b_points.json (it depends on the point found,
so it is not printed).  The outcome depends on the time limits; "# matches" means that the run completed.
Needs cypari2 and cysignals.  PARI stack 600 MB, at most 1.2 GB.
"""
import sys
import json
import time
from pathlib import Path
import cypari2
from cysignals.alarm import alarm, cancel_alarm, AlarmInterrupt
HERE = Path(__file__).resolve().parent
pari = cypari2.Pari()
pari.allocatemem(600 * 10 ** 6, silent=True)
pari.default('parisizemax', 1200 * 10 ** 6)
LIVE = ['sq:1356:+', 'sq:1356:-', 'sq:+14:+', 'sq:+23:-',
        'tw:1235:0:-', 'tw:1346:0:-', 'tw:1236:0:-', 'tw:1345:0:-', 'tw:1356:0:-',
        'tw:+15:0:-', 'tw:+45:0:-', 'tw:+16:0:-', 'tw:+46:0:-', 'tw:+25:0:-', 'tw:+35:0:-', 'tw:+26:0:-', 'tw:+36:0:-']
BUDGET = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
T0 = time.time()
tab = json.loads((HERE / 'M2_inventory.json').read_text())
pari.setrand(1)
curves = {}
for nm in LIVE:
    ai = [pari.subst(pari(c), pari('T'), pari('56/5')) for c in tab[nm]['ai']]
    Em = pari.ellinit(pari.ellminimalmodel(pari.ellinit([0, ai[0], 0, ai[1], ai[2]])))
    N = pari.ellglobalred(Em)[0]
    curves[nm] = {'E': Em, 'tors': [int(x) for x in pari.elltors(Em)[1]], 'Ndig': len(str(N)), 'hi': int(pari.ellrank(Em)[1]), 'P': None}


def accept(nm, P):
    E = curves[nm]['E']
    return len(P) == 2 and pari.ellisoncurve(E, P) and pari.ellorder(E, P) == 0


def timed(f, limit):
    try:
        alarm(limit)
        r = f()
        cancel_alarm()
        return r
    except (AlarmInterrupt, KeyboardInterrupt):
        cancel_alarm()
        return None
    except Exception:
        cancel_alarm()
        return None


for nm in LIVE:
    c = curves[nm]
    if c['Ndig'] <= 13 and time.time() - T0 < BUDGET:
        P = timed(lambda: pari.ellheegner(c['E']), 300)
        if P is not None and accept(nm, P):
            c['P'] = P; c['how'] = 'ellheegner'
for effort in (8, 12, 16):
    for nm in LIVE:
        c = curves[nm]
        if c['P'] is not None or time.time() - T0 > BUDGET:
            continue
        rk = timed(lambda: pari.ellrank(c['E'], effort), 150)
        if rk is None:
            continue
        for P in rk[3]:
            if accept(nm, P):
                c['P'] = P; c['how'] = 'ellrank effort %d' % effort
                break
found = 0; out = {}
for nm in LIVE:
    c = curves[nm]; E = c['E']
    line = '%-13s torsion %-7s conductor digits %2d  upper bound %d  point of infinite order: ' % (nm, c['tors'], c['Ndig'], c['hi'])
    if c['P'] is None:
        print(line + 'not found')
        continue
    found += 1
    P = c['P']
    tors = pari.elltors(E)[2]
    tpts = [pari('[0]')]
    gens = list(tors)
    if len(gens) == 1:
        tpts += [gens[0]]
    elif len(gens) == 2:
        tpts += [gens[0], gens[1], pari.elladd(E, gens[0], gens[1])]
    sat2 = not any(pari.ellisdivisible(E, pari.elladd(E, P, Tt), 2) for Tt in tpts)
    out[nm] = {'height': float(pari.ellheight(E, P)), 'found_by': c['how'], 'two_saturated': bool(sat2)}
    print(line + 'found (%s); 2-saturated modulo torsion: %s; with the upper bound %d: rank exactly 1 %s' % (
        'by ellheegner' if c['how'] == 'ellheegner' else 'by ellrank', 'yes' if sat2 else 'no', c['hi'], '(proved)' if c['hi'] == 1 else '(not proved)'))
(HERE / 'M2b_points.json').write_text(json.dumps(out, indent=1, sort_keys=True))
print('# live curves at (56, 5) with a checked point of infinite order: %d of 17' % found)
print('# matches')
