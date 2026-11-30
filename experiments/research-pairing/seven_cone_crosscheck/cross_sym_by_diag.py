"""Written by an AI model, not read by a person.

Cross-check (coordinator, round 14): the 2-Selmer dimensions of the 12 Jacobians of the symmetric cone family
(seven_cone_symmetric, statement 7H-S-6, computed there with hyp2descent.py) recomputed with the OTHER sub-agent's
independently written descent code, seven_cone_diagonal/h2descent.py (different author, different local sampling,
S = {2} + {p : p^2 | disc} instead of all bad primes).  The expected values below are those of 7H-S-6.
h2descent.py raises an error when its sampling of local points does not reach the known dimension of the local
image; in that case the seed is changed (seeds 1..6) and the number of seeds tried is printed.
PARI through cypari2; no Sage.  Run from the repository root:
    python3 -I experiments/research-pairing/seven_cone_crosscheck/cross_sym_by_diag.py
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'seven_cone_diagonal'))
import h2descent as hd
pari = hd.pari
x = pari('x')
pari("S(n,z)=if(n==0,1,if(n==1,z,z*S(n-1,z)-S(n-2,z)))")
def oddmodel(F, r):
    n = int(pari.poldegree(F))
    return pari("(F,r,n)->subst(z^n*subst(F,x,r+1/z),z,x)")(F, r, n)
EXPECT = {(4, "C1"): (2, 0), (4, "C2"): (0, 0), (4, "C3"): (2, 0), (4, "C4"): (5, 2), (5, "C1"): (2, 0), (5, "C2"): (3, 0),
          (5, "C3"): (3, 0), (5, "C4"): (4, 2), (6, "C1"): (4, 0), (6, "C2"): (1, 0), (6, "C3"): (3, 0), (6, "C4"): (5, 2)}
print("Written by an AI model, not read by a person.")
agree = 0
for k in (4, 5, 6):
    f1 = pari("4 + x*S(%d,x+2)^2" % (k - 1))
    for name, F in [("C1", f1), ("C2", oddmodel(-x * f1, 0)), ("C3", oddmodel((x + 4) * f1, -4)),
                    ("C4", pari.subst(-x * (x + 4) * f1, x, -x))]:
        got = None
        for seed in range(1, 7):
            try:
                D = hd.Descent(F, certify=True, verbose=False, seed=seed)
                got = (D.dim_sel, D.dim_2tors); break
            except RuntimeError:
                continue
        ok = got == EXPECT[(k, name)]
        agree += ok
        print("k = %d %s: (dim Sel^2, dim J(Q)[2]) with h2descent.py: %s (seeds tried: %d, S = %s); 7H-S-6: %s; %s" % (
            k, name, got, seed, D.S if got else '-', EXPECT[(k, name)], "agree" if ok else "DISAGREE"), flush=True)
print("agreement: %d of 12" % agree)
print("# matches" if agree == 12 else "# DIFFERS")
