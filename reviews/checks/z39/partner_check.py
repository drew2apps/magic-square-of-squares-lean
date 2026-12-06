"""Written by an AI model (z39), not read by a person.  Partner maps at the four pairs (sympy, exact)."""
import sympy as sp
t = sp.symbols('t')
def forms(m, n, x):  # FullSquares' five quantities (G1Full.lean / G1.lean)
    S = m*m + n*n
    F4 = S*(x**2 + 1)/2
    return [m**2 + n**2*x**2, F4, n**2 + m**2*x**2, F4 - 2*m*n*x, F4 + 2*m*n*x]
def sqclass_const(q):
    num, den = sp.fraction(sp.together(q))
    out = []
    for P in (num, den):
        c, fac = sp.factor_list(sp.Poly(P, t))
        if any(e % 2 for (_, e) in fac): return None
        out.append(sp.Rational(c))
    c = out[0] / out[1]
    return c if sp.sqrt(c).is_rational else None
print("Written by an AI model (z39), not read by a person.  Output of partner_check.py.")
for (m, n, M, N) in [(223,167,195,28), (719,161,440,279), (991,263,627,364), (609,200,809,409)]:
    a = forms(sp.Integer(m), sp.Integer(n), t)
    b = forms(sp.Integer(M), sp.Integer(N), (t+1)/(t-1))
    match = []
    for fb in b:
        hit = None
        for i, fa in enumerate(a):
            if sqclass_const(sp.cancel(fb/fa)) is not None:
                hit = i; break
        match.append(hit)
    S = m*m + n*n
    print(f"({m},{n}) -> ({M},{N}): partner form j at (t+1)/(t-1) = rational square * form i at t; i for j = 0..4: {match};"
          f" S = {S} square: {sp.sqrt(S).is_integer} (t = 1 is a solution iff S is a square)")
