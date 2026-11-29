"""Written by an AI model, not read by a person.

o1_quotients.py -- the first open orbit for exponents (1,1,1), support (0,1,-1), (1,-1,-1), (1,-1,1), (1,1,1):
an attempt to exclude it by elliptic quotients.  IT FAILS (every quotient found has positive rank); the output
records what was tried.

For each of the 192 (roles, signs) cases and each j in {2, 3}: eliminate the other angle, take the non-torsion
factor f(t1, tj) of the resultant.  When f = c2(t1) (tj^2 - 1) + c1(t1) tj, the equation says that cot(theta_j) is
the rational function -c1/(2 c2) of t1 = tan(theta_1/2); t_j rational forces D = c1^2 + 4 c2^2 to be a rational
square.  At a solution t1^2 + 1 is a square as well (tan(theta_1/4) rational).  D is even in t1; with u = t1^2 and
Ds = squarefree part of D(u), the script computes the Jacobians of y^2 = Ds, u Ds, (u+1) Ds, and, when (u+1) | Ds,
of y^2 = Ds/(u+1), u Ds/(u+1), whenever the right side has degree 3 or 4, and prints conductor and ellrank bounds.

Run from the repository root:  python3 -I experiments/research-pairing/nine_three_primes/o1_quotients.py
"""
import sys, itertools, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sympy as sp
import cypari2
pari = cypari2.Pari(); pari.allocatemem(1024 * 10 ** 6, silent=True)
ok = True
t1, t2, t3, u = sp.symbols('t1 t2 t3 u'); ts = (t1, t2, t3)

def ns(v):
    w = 1
    for vi, t in zip(v, ts): w = w * (((1 - t * t) + sp.I * vi * 2 * t) if vi else (1 + t * t))
    w = sp.expand(w)
    return sp.expand((w - w.subs(sp.I, -sp.I)) / (2 * sp.I))

S = ((0, 1, -1), (1, -1, -1), (1, -1, 1), (1, 1, 1))
NS = {v: ns(v) for v in S}
found = {}; nform = 0; nother = 0; ncases = 0
for roles in itertools.permutations(S):
    a, b, c, d = [NS[v] for v in roles]
    for sb, sc, sd in itertools.product([1, -1], repeat=3):
        ncases += 1
        P1 = sp.expand(sc * c - a - sb * b); P2 = sp.expand(sd * d - a + sb * b)
        for elim, tj in (('t3', t2), ('t2', t3)):
            R = pari.polresultant(pari(str(P1).replace('**', '^')), pari(str(P2).replace('**', '^')), elim)
            fa = pari.factor(R)
            for i in range(len(fa[0])):
                f = sp.Poly(sp.sympify(str(fa[0][i]).replace('^', '**')), tj)
                if f.degree() != 2 or sp.Poly(f.as_expr(), t1).degree() < 3: continue
                c2, c1, c0 = f.all_coeffs()
                if sp.expand(c2 + c0) != 0: nother += 1; continue
                nform += 1
                D = sp.Poly(sp.expand(c1 ** 2 + 4 * c2 ** 2), t1)
                if any(m[0] % 2 for m in D.monoms()): ok = False; continue
                Du = sp.Poly(sum(cf * u ** (m[0] // 2) for m, cf in zip(D.monoms(), D.coeffs())), u)
                Ds = sp.Poly(sp.sqf_part(Du.as_expr()), u).primitive()[1]
                if Ds.LC() < 0: Ds = -Ds
                cands = [Ds, Ds * sp.Poly(u, u), Ds * sp.Poly(u + 1, u)]
                q, r = sp.div(Ds, sp.Poly(u + 1, u))
                if r.is_zero: cands += [q, q * sp.Poly(u, u)]
                for g in cands:
                    if g.degree() in (3, 4): found.setdefault(str(g.as_expr()), 0); found[str(g.as_expr())] += 1
print("# o1_quotients.py: %d cases; factors of the form c2 (t^2 - 1) + c1 t: %d; degree-2 factors of other form: %d"
      % (ncases, nform, nother))
zero = 0
for g in sorted(found):
    E = pari.ellinit(pari("ellfromeqn(y^2-(%s))" % g.replace('**', '^').replace('u', 'x')))
    r = pari.ellrank(E)
    print("   y^2 = %-45s conductor %-7s ellrank bounds (%s, %s)   [met %d times]"
          % (g, pari.ellglobalred(E)[0], r[0], r[1], found[g]))
    if int(r[1]) == 0: zero += 1
print("quotients of rank 0: %d of %d" % (zero, len(found)))
print("# matches" if ok else "# DIFFERS")
