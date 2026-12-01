"""Written by an AI model, not read by a person.

Driver of the scan (round 17, sub-agent g1x).  For each m and each orbit of characters under the group of order 8
it computes modulo a prime: dim H_m^T (tensors regular on the smooth locus of V), the number of non-trivial linear
conditions for regularity along the exceptional curves over the eight triple points (exact criterion), their rank
and the dimension of the tensors regular on V~.  For characters invariant under part of the Klein group
{1, sigma, nu, sigma nu} (the part of the symmetry group that is affine in the chart) the space is split into
eigenspaces and the dimensions are added.  One JSON line per (m, T, eigenspace) is appended to the results file, so
an interrupted run loses nothing.  A dimension modulo p is an upper bound over Q; 0 is proved.

Usage (repository root):
  python3 -I experiments/research-pairing/round17_tensor_scan/ts_scan.py MODE MLIST OUTFILE [PRIME]
MODE = trivial (only T = {}) | all (51 orbits) | small (orbits with |T| <= 4).  MLIST e.g. "4 6 8 10".
Needs numpy and python-flint.
"""
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import ts_core as ts                                               # noqa: E402


def stabiliser_kind(T):
    T = frozenset(T)
    sig = frozenset((-i, j) for (i, j) in T) == T
    nu = frozenset((i, -j) for (i, j) in T) == T
    sn = frozenset((-i, -j) for (i, j) in T) == T
    if sig and nu:
        return 'klein'
    return 'sig' if sig else 'nu' if nu else 'signu' if sn else None


def sectors(kind):
    if kind is None:
        return [None]
    if kind == 'klein':
        return [('klein', a, b) for a in (1, -1) for b in (1, -1)]
    return [(kind, 1), (kind, -1)]


def best_rep(orbit):
    rank = {'klein': 0, 'sig': 1, 'nu': 1, 'signu': 1, None: 2}
    return min(orbit, key=lambda T: (rank[stabiliser_kind(T)], T))


if __name__ == '__main__':
    mode, ms, outname = sys.argv[1], [int(c) for c in sys.argv[2].split()], sys.argv[3]
    p = int(sys.argv[4]) if len(sys.argv) > 4 else ts.P1
    out = HERE / outname
    if not out.exists():
        out.write_text('Written by an AI model, not read by a person.\n')
    done = set()
    if out.exists():
        for line in out.read_text().splitlines():
            if not line.startswith('{'):
                continue
            r = json.loads(line)
            done.add((r['m'], tuple(map(tuple, r['T'])), json.dumps(r['sym']), r['p']))
    reps = ts.d4_orbits()
    todo = []
    for T0, orbit in reps:
        if mode == 'trivial' and len(T0) > 0:
            continue
        if mode == 'small' and len(T0) > 4:
            continue
        todo.append((best_rep(orbit), len(orbit)))
    todo.sort(key=lambda t: (len(t[0]), t[0]))
    for m in ms:
        for T, size in todo:
            for sym in sectors(stabiliser_kind(T)):
                key = (m, tuple(sorted(T)), json.dumps(sym), p)
                if key in done:
                    continue
                res, st, K, Nreg = ts.analyse(m, T, p, sym)
                res['orbit'] = size
                res['sym'] = sym
                with open(out, 'a') as f:
                    f.write(json.dumps(res) + '\n')
                print(time.strftime('%H:%M:%S'), json.dumps(res), flush=True)
