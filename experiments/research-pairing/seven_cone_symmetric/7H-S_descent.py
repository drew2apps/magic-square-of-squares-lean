"""Written by an AI model, not read by a person.

7H-S: 2-descent (hyp2descent.py; PARI through cypari2, no Sage) on the Jacobians of the four hyperelliptic quotient
curves of the symmetric cone supports (k,k),(k,-(k-1)),(k-1,-k), k = 4, 5, 6:

    C1: y^2 = f1(x),   C2: y^2 = -x f1(x),   C3: y^2 = (x+4) f1(x),   C4: y^2 = -x (x+4) f1(x),
    f1(x) = 4 + x S_(k-1)(x+2)^2,   S_n(2 cos t) = sin((n+1)t)/sin t.

C2 and C3 are put in odd degree by sending the rational Weierstrass point x = 0 (resp. x = -4) to infinity; C4 by
x -> -x.  Printed per curve: the field, S, dim L(S,2), the local images (dimension found / dimension expected),
dim Sel^2, dim J(Q)[2], the rank bound, the gcd of #J(F_p) (p odd, good, p <= 43), and the rank lower bound from the
known rational points (dimension of the span of the classes x(P) - T modulo squares; note that -T is a square in
Q[T]/(f1), so the point x = 0 of C1 is not seen by this bound).  bnfcertify is run on every field (the script
stops if it does not return 1), so the bounds do not depend on GRH.
Run from the repository root:  python3 -I experiments/research-pairing/seven_cone_symmetric/7H-S_descent.py
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from hyp2descent import pari, Descent, torsion_bound, odd_model, lower_bound_from_points

print("Written by an AI model, not read by a person.")
x = pari("x")
pari("S(n,z)=if(n==0,1,if(n==1,z,z*S(n-1,z)-S(n-2,z)))")
EXPECT = {(4, "C1"): 2, (4, "C2"): 0, (4, "C3"): 2, (4, "C4"): 3, (5, "C1"): 2, (5, "C2"): 3, (5, "C3"): 3, (5, "C4"): 2,
          (6, "C1"): 4, (6, "C2"): 1, (6, "C3"): 3, (6, "C4"): 3}
OK = True
for k in (4, 5, 6):
    f1 = pari("4 + x*S(%d,x+2)^2" % (k - 1))
    models = [("C1", f1, f1, None), ("C2", -x * f1, None, 0), ("C3", (x + 4) * f1, None, -4),
              ("C4", -x * (x + 4) * f1, pari.subst(-x * (x + 4) * f1, x, -x), None)]
    for name, h, F, r in models:
        if F is None:
            F, c = odd_model(h, r)
            tr = lambda X, r=r, c=c: c / (pari(X) - r)
        elif name == "C4":
            tr = lambda X: -pari(X)
        else:
            tr = lambda X: pari(X)
        D = Descent(F, certify=True, verbose=False)
        b = D.run()
        print("k = %d, %s: y^2 = %s; odd model:" % (k, name, {"C1": "f1", "C2": "-x f1", "C3": "(x+4) f1", "C4": "-x(x+4) f1"}[name]))
        print(D.report())
        tg, used = torsion_bound(F)
        print("  gcd of #J(F_p), p in %s: %d" % ([p for p, n in used], tg))
        pts = pari.hyperellratpoints(h, 1000)
        xs = sorted(set(str(P[0]) for P in pts if P[1] != 0), key=lambda s: int(s))
        lb = 0
        if xs:
            zs = [tr(v) for v in xs]
            lb = lower_bound_from_points(F, zs) - D.dimJ2
            lb = max(lb, 0)
        print("  known affine non-Weierstrass rational points (original model, height <= 1000): x in {%s}; classes x - T span dimension %d in L^*/L^*2" % (", ".join(xs), lb))
        complete = all(d["complete"] for d in D.local.values())
        print("  all local images complete: %s;  %d <= rank J(Q) <= %d" % (complete, lb, b))
        OK &= (b == EXPECT[(k, name)]) and complete and lb <= b
        sys.stdout.flush()
print("# matches" if OK else "# DIFFERS")
