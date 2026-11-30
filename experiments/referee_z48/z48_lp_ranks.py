"""Written by an AI model (z48), not read by a person.
z48_lp_ranks.py: PARI recomputation (own script) of LP section 1 and 5: for E1, E2 (627,364), E1', E2' (991,263),
E(14,d), E(23,-d) (models copied from LP.md) and their -1 twists: conductor, torsion, root number, ellrank upper and
lower bounds on every curve of the isogeny class; the -1 twist relations behind LP-N; and X9's rank-0 curve at (991,263)
(LEANABLE_ROUTES.md) compared by conductor and j-invariant with all of them."""
import os as _os, sys as _sys
from pathlib import Path as _P
_HERE = _P(__file__).resolve().parent
_REPO = _P(_os.environ.get('MSS_REPO') or _HERE.parents[1])   # reviews/referee_z48/ -> repository root
_sys.path.insert(0, str(_HERE))
import cypari2, time
pari = cypari2.Pari(); pari.allocatemem(2*10**9); pari.default('parisizemax', 4*10**9)
t0 = time.time()
C = {
 'E1':   [0, 1, 0, 15223208213202973031750280786182975, 372517508636065850025943055293341065999858640587423],
 'E2':   [0, -1, 0, 15223208213202973031750280786182975, -372517508636065850025943055293341065999858640587423],
 "E1'":  [0, 0, 0, 1167707536829734848966544488266308, 464122658533893810276011324079654285082852997630976],
 "E2'":  [0, 0, 0, 1167707536829734848966544488266308, -464122658533893810276011324079654285082852997630976],
 'E(14,d)':  [0, 1, 0, 2886129688298164378106722684590591, 148998179056972314020148649018293041677827927734271],
 'E(23,-d)': [0, 1, 0, -9021844464060727080567249465409409, -1065536839977348440557569074642072134560212252985729],
}
C['E(14,-d)'] = [0, -1, 0, C['E(14,d)'][3], -C['E(14,d)'][4]]
C['E(23,d)'] = [0, -1, 0, C['E(23,-d)'][3], -C['E(23,-d)'][4]]
X9 = [0, 0, 0, -1878229119697580700963, 450012107484003566240561001762]
def info(name, a):
    E = pari.ellinit(a)
    N = pari.ellglobalred(E)[0]; tors = pari.elltors(E)[1]; w = pari.ellrootno(E)
    cls = pari.ellisomat(E)[0]
    lo, hi = 0, 10**9; los = []
    for F in cls:
        Fe = pari.ellinit(F[0])
        r = pari.ellrank(Fe, 1)
        lo = max(lo, int(r[0])); hi = min(hi, int(r[1])); los.append((int(r[0]), int(r[1])))
    print('%-9s N = %s (%.2e), torsion %s, root number %+d, class of %d: ellrank effort 1 per curve %s -> %d <= rank <= %d'
          % (name, pari.factor(N), float(N), tors, int(w), len(cls), los, lo, hi))
    return E, N, E[12], lo, hi
R = {k: info(k, v) for k, v in C.items()}
ok = R['E1'][4] == 1 and all(R[k][4] == 2 for k in ("E2", "E1'", "E2'", 'E(14,d)', 'E(23,-d)')) and R['E(14,-d)'][4] == 1 and R['E(23,d)'][4] == 1
# -1 twists (LP-N): E2 = E1^(-1), E2' = E1'^(-1): ellinit(elltwist(E, -4)) isomorphic?
for a, b in (('E1', 'E2'), ("E1'", "E2'"), ('E(14,d)', 'E(14,-d)'), ('E(23,-d)', 'E(23,d)')):
    tw = pari.ellinit(pari.elltwist(R[a][0], -4))
    iso = pari.ellminimalmodel(tw)[:5] == pari.ellminimalmodel(R[b][0])[:5]
    print('%s twisted by -1 (Q(i)) is %s: %s' % (a, b, iso)); ok &= iso
EX, NX, jX, lo, hi = info('X9 curve', X9)
print('X9 curve: conductor equal to any LP curve: %s; j equal to any: %s' % ([k for k in R if R[k][1] == NX], [k for k in R if R[k][2] == jX]))
ok &= hi == 0 and not [k for k in R if R[k][1] == NX]
print('time %.1f s' % (time.time() - t0))
print('# matches' if ok else '# DIFFERS')
