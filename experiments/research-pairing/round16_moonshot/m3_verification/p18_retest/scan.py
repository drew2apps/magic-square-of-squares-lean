"""Written by an AI model (p18), not read by a person.

Driver of the retest (see sdx.py for the mathematics).  For each m and each D4-orbit of characters T:
  n     = number of unknowns (dimension of H^0(S^m Omega(N + m)));
  d0    = dim H_m^T (regular on the smooth locus of V);
  dnu   = dim of the subspace with nu >= m at every node (the criterion of MOONSHOT_M3.md 10.1 (4), sufficient);
  dreg  = dim of the subspace regular on the minimal resolution (exact criterion);
and, when dreg > 0, inside the regular subspace: dH (vanishing on the pull-back of a general line), dE (vanishing
along all 256 exceptional curves), dC (vanishing on the 128 conics).  All modulo the prime given (default
1000000007): upper bounds for the dimensions over Q; 0 is proved.
Usage:  python3 -I scan.py "5 6 7 8" [prime] [trivial]   (needs numpy and python-flint; "trivial": only T = {})
"""
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sdx                                                            # noqa: E402


def analyse(m, T, p):
    sp = sdx.Space(m, T, p)
    if sp.n == 0:
        return sp, None
    L = sp.all_line_rows()
    d0 = sp.n - sdx.rank(L, p)
    if d0 == 0:
        return sp, (sp.n, 0, 0, 0, None, None, None)
    nodes_nu = sp.all_node_rows(exact=False)
    nodes_ex = sp.all_node_rows(exact=True)
    dnu = sp.n - sdx.rank(L + nodes_nu, p)
    dreg = sp.n - sdx.rank(L + nodes_ex, p)
    dH = dE = dC = None
    if dreg:
        base = L + nodes_ex
        dH = sp.n - sdx.rank(base + sp.generic_line_rows(), p)
        dE = sp.n - sdx.rank(base + sp.all_node_rows(exact=True, shift=1), p)
        dC = sp.n - sdx.rank(base + sp.conic_rows(), p)
    return sp, (sp.n, d0, dnu, dreg, dH, dE, dC)


def main():
    ms = [int(c) for c in (sys.argv[1] if len(sys.argv) > 1 else '5 6 7 8').split()]
    p = int(sys.argv[2]) if len(sys.argv) > 2 else 1000000007
    reps = sdx.d4_orbits()
    if len(sys.argv) > 3 and sys.argv[3] == 'trivial':
        reps = [(T, n) for T, n in reps if not T]
    print('Written by an AI model (p18), not read by a person: output of scan.py "%s" %d.' % (' '.join(map(str, ms)), p))
    print('orbits of the 256 characters under D4: %d (sizes sum to %d)' % (len(reps), sum(s for _, s in reps)),
          flush=True)
    for m in ms:
        t0 = time.time()
        tot = [0, 0, 0]
        for T, size in reps:
            t1 = time.time()
            sp, dims = analyse(m, T, p)
            if dims is None or dims[1] == 0:
                continue
            n, d0, dnu, dreg, dH, dE, dC = dims
            tot[0] += size * d0
            tot[1] += size * dnu
            tot[2] += size * dreg
            extra = '' if not dreg else '; inside it, vanishing on H: %d, on the exceptional curves: %d, on the conics: %d' % (dH, dE, dC)
            print('m = %d, T = %s (orbit of %d): unknowns %d, d0 = %d, nu >= m: %d, regular on V~ (exact): %d%s  [%.0f s]'
                  % (m, sdx.tname(T), size, n, d0, dnu, dreg, extra, time.time() - t1), flush=True)
        print('m = %d: sums over %s: d0 = %d, nu >= m: %d, regular on V~ (exact): %d  [%.0f s]'
              % (m, 'the 256 characters' if len(reps) == 51 else 'the trivial character only',
                 tot[0], tot[1], tot[2], time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
