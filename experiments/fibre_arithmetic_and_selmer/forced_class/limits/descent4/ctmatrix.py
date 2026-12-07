# Written with Claude (an AI model), 6 December 2026 (UTC), research round r30 (source `r30/descent4/ctmatrix.py`); copied into the repository by
# INT31 for release 0.9.1; give it the repository's scripts/census/g1_full/rank_second.py as <patched> (INT31 added one
# statement that turns on its opt-in fallback WIDE_LOCAL_XS). Not checked by a person.
"""r30 (AI-written, unreviewed): the full Cassels-Tate pairing matrix on Sel^2(E') for given ratios, with the
repository's DFull (patched local_xs from dfull_local_xs.diff), E': y^2 = prod(x - e_i), e = (-2bm^2n^2, -2bm^4, -2bn^4).
The kernel of this pairing is the image of Sel^4 -> Sel^2. rank E'(Q) <= dim ker - 2 (E'[2] = (Z/2)^2).
Also PARI ellrank (effort 2) on every curve in the isogeny class (ellisomat).
Usage: python3 -I ctmatrix.py <repo> <patched_rank_second.py> m:n ..."""
import sys, os, random, importlib.util
repo, patched = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(repo, 'scripts/census/g1_full'))
spec = importlib.util.spec_from_file_location('rank_second_patched', patched); RS = importlib.util.module_from_spec(spec); spec.loader.exec_module(RS); RS.WIDE_LOCAL_XS = True   # INT31: the repository's file has round 30's fix as an opt-in (0.9.1)
RI = RS.RI
import cypari2; pari = cypari2.Pari(); pari.allocatemem(10**9)
def sqf(x): return RI.sqfree_part(x)
def rank2(rows):
    rows = [int(''.join('1' if v == -1 else '0' for v in r) or '0', 2) for r in rows]; rk = 0
    for bit in reversed(range(64)):
        piv = next((i for i, r in enumerate(rows) if r >> bit & 1), None)
        if piv is None: continue
        p = rows.pop(piv); rk += 1; rows = [r ^ p if r >> bit & 1 else r for r in rows]
    return rk
for arg in sys.argv[3:]:
    m, n = map(int, arg.split(':')); b = m*m + n*n
    es = [-2*b*m*m*n*n, -2*b*m**4, -2*b*n**4]
    sel = RS.full_selmer2(es, random.Random(1))[2]
    c = (1, sqf(2*b))
    M = []
    for si in sel:
        D = RS.DFull(es, (sqf(si[0]), sqf(si[1])))
        M.append([D.pairing(sj)[0] for sj in sel])
    sym = all(M[i][j] == M[j][i] for i in range(len(sel)) for j in range(len(sel)))
    rk = rank2(M); ker = len(sel) - rk
    E = pari('ellinit(ellfromeqn(y^2-(x-(%d))*(x-(%d))*(x-(%d))))' % tuple(es))
    iso = pari.ellisomat(E); rr = []
    for cur in iso[0]:
        Ek = pari.ellinit(cur[0])
        r = pari.ellrank(Ek, 2); rr.append((int(r[0]), int(r[1]), int(r[2])))
    print(arg, 'b', b, 'sel_dim', len(sel), 'CT matrix', M, 'symmetric', sym, 'rank', rk,
          'ker_dim', ker, 'rank_bound_from_CT', ker - 2, 'ellrank_isogeny_class', rr, flush=True)
