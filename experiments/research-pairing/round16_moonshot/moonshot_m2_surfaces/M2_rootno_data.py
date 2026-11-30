"""Written by an AI model, not read by a person.

M2_rootno_data.py: root numbers of the 17 live routes (the route classes of generic rank 0) at every exceptional
pair (r, s), r > s > 0 coprime of opposite parity, r <= RMAX.  Run from the repository root:

    python3 -I experiments/research-pairing/moonshot_m2_surfaces/M2_rootno_data.py 190     (about 3 minutes)
    python3 -I experiments/research-pairing/moonshot_m2_surfaces/M2_rootno_data.py 450     (about 15 minutes)

Writes M2_rootno_data_r<RMAX>.jsonl next to this file (one line per pair) and prints a summary.  Per pair and curve:
  w     PARI's global root number (ellrootno);
  w2    PARI's local root number at 2;
  wodd  the product over the odd bad primes of the local root numbers computed HERE from the reduction type and
        Legendre symbols (Rohrlich's formulas): I_n: -(-c6/p); I_n^*, I_0^*: (-1/p); other additive types at
        p >= 5: (-1/p), (-3/p), (-2/p) for e = 12/gcd(12, v(Delta)) = 2 or 6, 3, 4.  At p = 3 with additive
        reduction other than I_n^* (n >= 1) or I_0^* with conductor exponent 2, PARI's local root number is used
        and the case is counted ("fallback").  The Kodaira types are PARI's (elllocalred via ellglobalred).
  and the numbers of prime factors om(a), om1(a), om(b), om1(b), om(k) (om1: primes = 1 mod 8) of
  a = r^2 - 2rs - s^2, b = r^2 + 2rs - s^2, k = r^2 + s^2.
The check w = -w2 * wodd is made on every curve and counted.  Deterministic.  Needs cypari2.
"""
import sys
import json
from pathlib import Path
from math import gcd
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from M2_lib import *  # noqa: E402,F401

LIVE = ['sq:1356:+', 'sq:1356:-', 'sq:+14:+', 'sq:+23:-',
        'tw:1235:0:-', 'tw:1346:0:-', 'tw:1236:0:-', 'tw:1345:0:-', 'tw:1356:0:-',
        'tw:+15:0:-', 'tw:+45:0:-', 'tw:+16:0:-', 'tw:+46:0:-', 'tw:+25:0:-', 'tw:+35:0:-', 'tw:+26:0:-', 'tw:+36:0:-']


def local_odd(Em, p, f, kod, c4, c6, D):
    """Local root number at the odd prime p from the reduction type; returns (w_p, used_fallback)."""
    if kod >= 5:                                   # I_n, n >= 1
        return -int(pari.kronecker(-c6, p)), 0
    if kod <= -5:                                  # I_n^*, n >= 1
        return int(pari.kronecker(-1, p)), 0
    if kod == -1 and (p >= 5 or f == 2):           # I_0^*, a ramified quadratic twist of good reduction
        return int(pari.kronecker(-1, p)), 0
    if p >= 5:
        e = 12 // gcd(12, int(pari.valuation(D, p)))
        return int(pari.kronecker({2: -1, 6: -1, 3: -3, 4: -2}[e], p)), 0
    return int(pari.ellrootno(Em, p)), 1


def omega(n, cls=None):
    fa = pari.factor(abs(n))
    ps = [int(p) for p in fa[0]] if abs(n) > 1 else []
    return len(ps) if cls is None else sum(1 for p in ps if p % 8 == cls)


def main():
    RMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 190
    tab = json.loads((HERE / 'M2_inventory.json').read_text())
    models = [[pari(c) for c in tab[nm]['ai']] for nm in LIVE]
    out = (HERE / ('M2_rootno_data_r%d.jsonl' % RMAX)).open('w')
    npairs = 0; ncurves = 0; bad = 0; fb = 0
    for r in range(2, RMAX + 1):
        for s in range(1, r):
            if gcd(r, s) != 1 or (r - s) % 2 == 0:
                continue
            t0 = '%d/%d' % (r, s)
            ws = ''; w2s = ''; wos = ''
            for ai in models:
                E = pari.ellinit(numeric_model(ai, t0))
                Em = pari.ellinit(pari.ellminimalmodel(E))
                w = int(pari.ellrootno(Em)); w2 = int(pari.ellrootno(Em, 2))
                gr = pari.ellglobalred(Em)
                fa = gr[3]; loc = gr[4]
                c4 = Em[9]; c6 = Em[10]; D = Em[11]
                wo = 1
                for i in range(len(fa[0])):
                    p = int(fa[0][i])
                    if p == 2:
                        continue
                    wp, used = local_odd(Em, p, int(loc[i][0]), int(loc[i][1]), c4, c6, D)
                    wo *= wp; fb += used
                ncurves += 1
                if w != -w2 * wo:
                    bad += 1
                ws += '+' if w == 1 else '-'; w2s += '+' if w2 == 1 else '-'; wos += '+' if wo == 1 else '-'
            a = r * r - 2 * r * s - s * s; b = r * r + 2 * r * s - s * s; k = r * r + s * s
            om = [omega(a), omega(a, 1), omega(b), omega(b, 1), omega(k)]
            out.write(json.dumps({'r': r, 's': s, 'w': ws, 'w2': w2s, 'wodd': wos, 'om': om}) + '\n')
            npairs += 1
        out.flush()
    out.close()
    print('# RMAX = %d: pairs %d, curves %d' % (RMAX, npairs, ncurves))
    print('# w = -w2 * wodd (own local formula at the odd primes): failures %d of %d; fallbacks to PARI at p = 3: %d' % (bad, ncurves, fb))
    print('# matches' if bad == 0 else '# DIFFERS')


main()
