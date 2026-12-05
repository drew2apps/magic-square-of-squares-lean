"""Written by an AI model (REV25-A), not read by a person.

Route (a)'s lower-bound side recomputed by REV25-A's own code (rv_lower.py) at G1E's 544 specialisations, with
G1E's matrices C_j: for the slope of index i of lines_1977.txt, every special point that G1E stored for that slope
(deg_bound + 6 > i; deg_bound = 234 for x = 0, +-1; 467 for y = k, x + y = k, alpha = 0; 538 for alpha = +-beta;
305 for infinity) is recomputed and compared with gen_spec/spec_c<c>.json (contents and the chain of every minor at
every centre), and checked against the reference region of c* = -2 (out_c-2.json, REV25-A's own reference).
One JSON per slope in OUTDIR (restartable: an existing file is skipped).

Usage: python3 rv_batch.py TENSORFILE LINES GENSPECDIR OUTDIR START STOP
"""
import json
import os
import sys
import time
from fractions import Fraction as Fr

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rv_lower as RL   # noqa: E402

BOUND = {'x=0': 234, 'x=1': 234, 'x=-1': 234, 'inf': 305, 'alpha=beta': 538, 'alpha=-beta': 538}


def bound(name):
    return BOUND.get(name, 467)


def in_region(chain, cont, ref_chain, ref_cont):
    """chain (vertices of the Newton polygon of Mhat) with content cont lies in the region
    {a >= ref_cont, (a - ref_cont, b) on or above ref_chain}, i.e. every vertex (a + cont - ref_cont, b) is on or
    above the reference polygon (piecewise linear, extended vertically at a = 0 and horizontally at b = 0)"""
    if cont < ref_cont:
        return False
    shift = cont - ref_cont
    for a, b in chain:
        a = a + shift
        # reference boundary value at abscissa a: the smallest b' with (a, b') in the region
        rc = ref_chain
        if a >= rc[-1][0]:
            bmin = rc[-1][1]
        else:
            bmin = None
            for (a1, b1), (a2, b2) in zip(rc, rc[1:]):
                if a1 <= a <= a2:
                    bmin = Fr(b1) + Fr(b2 - b1) * Fr(a - a1, a2 - a1)
                    break
            if bmin is None:          # a < rc[0][0] (cannot happen: rc[0][0] == 0)
                return False
        if b < bmin:
            return False
    return True


def main():
    tf, lines, gsd, outd, start, stop = sys.argv[1:7]
    start, stop = int(start), int(stop)
    os.makedirs(outd, exist_ok=True)
    T = RL.load(tf)
    ref = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out_c-2.json')))['points']
    L = [l.split() for l in open(lines) if l.strip() and not l.startswith(('#', 'Written'))]
    for idx in range(start, stop):
        i, c, c1, c0 = (int(v) for v in L[idx])
        assert i == idx and c1 == c and c0 == 5 - 2 * c
        fn = os.path.join(outd, 'rv_c%d.json' % c)
        if os.path.exists(fn):
            continue
        t0 = time.time()
        names = [n for n in list(BOUND) + ['y=0', 'y=1', 'y=-1', 'x+y=0', 'x+y=2', 'x+y=-2', 'alpha=0']
                 if bound(n) + 6 > idx]
        ln = RL.Line(c1, c0)
        Ms = RL.minors(T, ln)
        lay = {n: (s, ce) for n, s, ce in RL.special_layout(Fr(c1), Fr(c0))}
        lay['inf'] = (None, [('curve', Fr(c1), Fr(c0))])
        g = json.load(open(os.path.join(gsd, 'spec_c%d.json' % c)))['data']
        res = {}
        nd = 0
        nout = 0
        for n in names:
            s, centres = lay[n]
            Hs = [RL.shift_x(M, s) for M in Ms] if s is not None else [RL.at_infinity(M) for M in Ms]
            cont = [RL.content(H) for H in Hs]
            Hh = [RL.divide_content(H, cc) for H, cc in zip(Hs, cont)]
            chains = [[RL.lower_hull(RL.a_orders(H, ce)) for H in Hh] for ce in centres]
            # compare with G1E's stored data
            gv = g.get(n)
            same = gv is not None and gv['content'] == cont and len(gv['centres']) == len(chains) and all(
                [tuple(v) for v in gv['centres'][k]['minors'][j]['chain']] == list(chains[k][j])
                for k in range(len(chains)) for j in range(3))
            if not same:
                nd += 1
            # containment in REV25-A's own c* = -2 reference region
            rv = ref[n]
            inside = all(in_region(chains[k][j], cont[j], [tuple(v) for v in rv['centres'][k]['chains'][j]],
                                   rv['content'][j]) for k in range(len(chains)) for j in range(3))
            if not inside:
                nout += 1
            res[n] = {'content': cont, 'chains': chains, 'same_as_g1e': same, 'in_ref_region': inside}
        out = {'note': 'Written by a program of REV25-A (an AI model); not read by a person.',
               'index': idx, 'slope': c, 'line': [c1, c0], 'points': res, 'n_points': len(names),
               'n_differ_from_g1e': nd, 'n_outside_ref': nout, 'g1e_points_stored': sorted(g),
               'time': round(time.time() - t0, 1)}
        with open(fn + '.tmp', 'w') as f:
            json.dump(out, f)
        os.replace(fn + '.tmp', fn)
        print('%d c=%d points=%d differ=%d outside=%d g1e_stored=%d %.1fs' % (
            idx, c, len(names), nd, nout, len(g), time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
