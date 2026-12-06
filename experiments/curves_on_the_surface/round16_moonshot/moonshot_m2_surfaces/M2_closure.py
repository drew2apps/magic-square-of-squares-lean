"""Written by an AI model, not read by a person.

M2_closure.py: on the pairs (r, s) with r <= RCAP, which pairs have a live route of proved rank 0 (PARI ellrank,
effort 1: 2-descent and Cassels pairing)?  Run from the repository root (after M2_rootno_data.py 190):

    python3 -I experiments/research-pairing/moonshot_m2_surfaces/M2_closure.py 60 > .../M2_closure_r60.txt

For each pair the routes with root number +1 are tried in the fixed order of LIVE until one has upper bound 0.
Printed: the number of pairs with some route of proved rank 0 ("rank-0 route found"), with some w = +1 route but
none of proved rank 0 ("w = +1 somewhere, no rank 0 proved": for each such pair the least upper bound over its
w = +1 routes), and with no w = +1 route (the residual of M2-9).  Also the full list of bounds at the residual
pair (56, 5).
A rank-0 route closes the pair of ratios only together with the class step of the chain (step 3 of
SECOND_DESCENT_CHAIN.md, five classes) at that ratio, which is NOT checked here.
Needs cypari2.  Deterministic (PARI's ellrank with a fixed seed).
"""
import sys
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from M2_lib import *  # noqa: E402,F401

LIVE = ['sq:1356:+', 'sq:1356:-', 'sq:+14:+', 'sq:+23:-',
        'tw:1235:0:-', 'tw:1346:0:-', 'tw:1236:0:-', 'tw:1345:0:-', 'tw:1356:0:-',
        'tw:+15:0:-', 'tw:+45:0:-', 'tw:+16:0:-', 'tw:+46:0:-', 'tw:+25:0:-', 'tw:+35:0:-', 'tw:+26:0:-', 'tw:+36:0:-']
RCAP = int(sys.argv[1]) if len(sys.argv) > 1 else 60
tab = json.loads((HERE / 'M2_inventory.json').read_text())
models = [[pari(c) for c in tab[nm]['ai']] for nm in LIVE]
rows = [json.loads(l) for l in (HERE / 'M2_rootno_data_r190.jsonl').read_text().splitlines()]
rows = [x for x in rows if x['r'] <= RCAP]
pari.setrand(1)


def bounds(i, r, s):
    E = pari.ellinit(numeric_model(models[i], '%d/%d' % (r, s)))
    Em = pari.ellinit(pari.ellminimalmodel(E))
    rk = pari.ellrank(Em, 1)
    return int(rk[0]), int(rk[1])


first = {}; none = []; resid = []; viol = 0
by_route = [0] * len(LIVE)
frey_only = 0
for x in rows:
    r, s = x['r'], x['s']
    plus = [i for i in range(len(LIVE)) if x['w'][i] == '+']
    if not plus:
        resid.append((r, s)); continue
    found = None; best = None
    for i in plus:
        lo, hi = bounds(i, r, s)
        if hi % 2 == 1 and lo == hi:
            viol += 1                       # an odd rank with root number +1 would contradict the parity theorem
        if best is None or hi < best:
            best = hi
        if hi == 0:
            found = i; break
    if found is None:
        none.append((r, s, best))
    else:
        first[(r, s)] = found; by_route[found] += 1
        if found <= 1:
            frey_only += 1
print('# pairs with r <= %d: %d' % (RCAP, len(rows)))
print('# a route of proved rank 0 found: %d (first such route in the order of LIVE: %s)' % (len(first), {LIVE[i]: c for i, c in enumerate(by_route) if c}))
print('#   of these by one of the two Frey curves: %d' % frey_only)
print('# some route with w = +1, none of proved rank 0: %d' % len(none))
print('#   (r, s, least upper bound over the w = +1 routes): %s' % none)
print('# no route with w = +1 (residual): %d: %s' % (len(resid), resid))
print('# parity violations (w = +1 and proved odd rank): %d' % viol)
if RCAP >= 56 or True:
    print('# the residual pair (56, 5), ratio (3111, 560): root number and PARI bounds [lo, hi] of each route (hi is proved; lo = 1 is returned without a point and assumes Sha[2^inf] finite)')
    x = [y for y in json.loads('[' + ','.join((HERE / 'M2_rootno_data_r190.jsonl').read_text().splitlines()) + ']') if (y['r'], y['s']) == (56, 5)][0]
    for i, nm in enumerate(LIVE):
        lo, hi = bounds(i, 56, 5)
        print('#   %-13s w = %s1  bounds [%d, %d]' % (nm, x['w'][i], lo, hi))
print('# matches' if viol == 0 else '# DIFFERS')
