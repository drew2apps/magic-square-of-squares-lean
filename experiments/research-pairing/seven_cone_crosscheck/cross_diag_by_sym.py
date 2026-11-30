"""Written by an AI model, not read by a person.

Cross-check (coordinator, round 14): the 2-Selmer dimensions of the Jacobians used in the diagonal cone family
(seven_cone_diagonal, statement 7H-D-1, computed there with h2descent.py) recomputed with the OTHER sub-agent's
independently written descent code, seven_cone_symmetric/hyp2descent.py (S = all primes dividing the discriminant).
Curves: D1 for k = 4, 5, 6 (the ones the closures use), and A0, B0 (k = 4), A0 (k = 5); with the argument "all"
also B0 (k = 6) (slow: about 20 minutes).  The expected values are those of the table of 7H-D-1.
PARI through cypari2; no Sage.  Run from the repository root:
    python3 -I experiments/research-pairing/seven_cone_crosscheck/cross_diag_by_sym.py [all]
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'seven_cone_symmetric'))
from hyp2descent import pari, Descent, odd_model
EXP = {(4, 'D1'): (2, 0), (5, 'D1'): (3, 0), (6, 'D1'): (4, 0), (4, 'A0'): (3, 0), (4, 'B0'): (4, 1), (5, 'A0'): (5, 0)}
if len(sys.argv) > 1 and sys.argv[1] == 'all': EXP[(6, 'B0')] = (6, 1)
print("Written by an AI model, not read by a person.")
agree = 0
for k in (4, 5, 6):
    P = pari("(k)->subst((1+t^2)^k + imag((1+I*t)^(2*k)) + (1+t^2)*imag((1+I*t)^(2*k-2)),t,x)")(k)
    HH = P * pari.subst(P, 'x', pari('-x'))
    H = pari("(HH,k)->sum(i=0,2*k,polcoef(HH,2*i)*x^i)")(HH, k)
    rP = -pari.polcoef(pari.factor(P)[0, 0], 0)
    for name, F, r in [("D1", H, 1), ("A0", P, rP), ("B0", P * pari('1+x^2'), rP)]:
        if (k, name) not in EXP: continue
        Fo, c = odd_model(F, r)
        D = Descent(Fo, certify=True, verbose=False)
        b = D.run()
        complete = all(d["complete"] for d in D.local.values())
        got = (b + D.dimJ2, D.dimJ2)
        ok = complete and got == EXP[(k, name)]
        agree += ok
        print("k = %d %s: (dim Sel^2, dim J(Q)[2]) with hyp2descent.py: %s, local images complete: %s; 7H-D-1: %s; %s" % (
            k, name, got, complete, EXP[(k, name)], "agree" if ok else "DISAGREE"), flush=True)
print("agreement: %d of %d" % (agree, len(EXP)))
print("# matches" if agree == len(EXP) else "# DIFFERS")
