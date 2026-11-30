"""Written by an AI model, not read by a person.

Statement 7C-P ("pinched" supports).  For a support and sign pattern that the inequalities leave open, and a choice
of irreducible factors F1 (value divisible by q^(2h)) and F2 (value divisible by p^(2j)) with
deg F1 * deg F2 = 16 j h, the inequalities bound the cofactors r1 = |F1|/q^(2h), r2 = |F2|/p^(2j).  Then
    F1(pi) = +-r1 N(sigma)^(2h),   F2(sigma) = +-r2 N(pi)^(2j),   relation = 0
is a zero-dimensional system: with pi = lam (1 + tau i), sigma = mu (1 + rho i),
    R(tau, rho) = 0                                   (the relation, bihomogeneous)
    f1(tau)^(4j) f2(rho)^(d1) = +- r1^(4j) r2^(d1) (1 + rho^2)^(8jh) (1 + tau^2)^(2 j d1)      (d1 = deg F1)
and its rational solutions are found exactly (resultant in rho, rational roots, back-substitution).  A solution is
"admissible" unless tau or rho is 0, +-1 or infinity (then pi or sigma is not a Gaussian prime of odd norm, or the
point is at infinity).  No admissible rational solution for every (r1, r2, sign) closes the case for all primes.
Run from the repository root:  python3 -I experiments/research-pairing/seven_cyclotomic/pinch.py [KMAX]
"""
import sys, pathlib, re, time
from fractions import Fraction as Fr
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cyc7
from cyc7 import (infeasible, floor_ineqs, c2_ineqs, no_prime_pair, ineq_q_le, ineq_p_le, old_step, l1_cyclo,
                  has_exceptional, exceptional_ok)
import sympy as sp
import cypari2
pari = cypari2.Pari(); pari.allocatemem(4*10**9)
a, b, X, Y = sp.symbols('a b X Y')
I = sp.I
_fp = {}
def factor_polys(n, s):
    """irreducible factors over Q(i) of X^n - s Y^n, each as (degree, L1, integer polynomial F(a, b)) where the
    factor evaluated at X = a + b i, Y = a - b i equals unit * (1+i)^e * F(a, b)."""
    if (n, s) in _fp: return _fp[(n, s)]
    out = []
    _, fl = sp.factor_list(X**n - s*Y**n, X, Y, extension=[I])
    for f, mult in fl:
        assert mult == 1
        pf = sp.Poly(f, X, Y); deg = pf.total_degree()
        L1 = sum(abs(complex(c)) for c in pf.coeffs())
        L1 = Fr(int(round(L1*1000)) + 1, 1000)                       # upper bound for the coefficient sum
        g = sp.expand(f.subs({X: a + I*b, Y: a - I*b}))
        F = None
        for u in (1, I, 1 - I, 1 + I):
            gu = sp.expand(g*u)
            if sp.im(sp.Poly(gu, a, b).LC()) == 0 and all(sp.im(c) == 0 for c in sp.Poly(gu, a, b).coeffs()):
                F = sp.Poly(gu, a, b); break
        assert F is not None
        cont = sp.gcd_list([int(c) for c in F.coeffs()])
        F = sp.Poly(F.as_expr()/cont, a, b)
        out.append((deg, L1, F))
    _fp[(n, s)] = out
    return out

def case_data(shape, k, l, data, eps):
    """((n_q, s_q, h), (n_p, s_p, j), base inequalities, lines) for a support that is full at neither prime."""
    e2, e3 = eps[1], eps[2]; base = []
    if shape == '2a':
        m, n = data; j = k - abs(m); h = l - abs(n)
        if h < 1 or j < 1: return None
        Q = (4*k, e2, h); P = (4*l, -e2, j)
        lines = [(k, l), (k, -l), (m, n)]
    else:
        n2, m3 = data; h = l - abs(n2); j = k - abs(m3)
        t = j if m3 >= 0 else 2*k - j; s = h if n2 >= 0 else 2*l - h
        Q = (2*t, -e3, h); P = (2*s, -e2, j)
        lines = [(k, l), (k, n2), (m3, l)]
    K, bb = old_step(Q[0], Q[1]); base.append(ineq_q_le(2*h, K, bb))
    K, bb = old_step(P[0], P[1]); base.append(ineq_p_le(2*j, K, bb))
    if l - h >= 1: base.append(ineq_q_le(2*(l-h), 3, 2*k))
    if k - j >= 1: base.append(ineq_p_le(2*(k-j), 3, 2*l))
    return Q, P, base, lines

# ---- polynomials in tau, rho (Gaussian arithmetic on pairs of sympy Polys)
tau, rho = sp.symbols('tau rho')
def gp_mul(x, y): return (sp.expand(x[0]*y[0] - x[1]*y[1]), sp.expand(x[0]*y[1] + x[1]*y[0]))
def gp_pow(x, n):
    r = (sp.Integer(1), sp.Integer(0))
    for _ in range(n): r = gp_mul(r, x)
    return r
def relation_poly(k, l, lines, eps, coef3=(1, 1)):
    """coef3 = (num, den) weights the third line (controls only)."""
    PI = (sp.Integer(1), tau); SG = (sp.Integer(1), rho)
    tot = 0
    for e, (m, n) in zip((eps[0]*coef3[1], eps[1]*coef3[1], eps[2]*coef3[0]), lines):
        Pm = gp_pow(PI, 4*abs(m));  Pm = Pm if m >= 0 else (Pm[0], -Pm[1])
        Sn = gp_pow(SG, 4*abs(n));  Sn = Sn if n >= 0 else (Sn[0], -Sn[1])
        tot += e*(1 + tau**2)**(2*(k - abs(m)))*(1 + rho**2)**(2*(l - abs(n)))*gp_mul(Pm, Sn)[1]
    return sp.expand(tot)
def to_pari(expr):
    return pari(str(sp.expand(expr)).replace('**', '^').replace('tau', 't').replace('rho', 'r'))
BAD = {Fr(0), Fr(1), Fr(-1)}
def rational_roots(pol):
    if pari.poldegree(pol) < 1: return []
    return [Fr(int(pari.numerator(x)), int(pari.denominator(x))) for x in pari.nfroots(None, pol)]

def admissible_points(Rp, U, V, const):
    """admissible rational (tau, rho) with R = 0 and U - const*V = 0; None if the resultant vanishes identically."""
    S = U - pari(f"{const.numerator}/{const.denominator}")*V
    res = pari.polresultant(Rp, S, 'r')
    if res == 0: return None
    pts = []
    for t0 in [x for x in rational_roots(res) if x not in BAD]:
        tv = pari(f"{t0.numerator}/{t0.denominator}")
        Rt = pari.subst(Rp, 't', tv); St = pari.subst(S, 't', tv)
        if Rt == 0 or St == 0: return None
        g = pari.gcd(Rt, St)
        if pari.poldegree(g) >= 1:
            pts += [(t0, x) for x in rational_roots(g) if x not in BAD]
    return pts
def pinch_polys(k, l, lines, eps, F1, F2, h, j, coef3=(1, 1)):
    d1 = F1.total_degree()
    f1 = F1.as_expr().subs({a: 1, b: tau}); f2 = F2.as_expr().subs({a: 1, b: rho})
    Rp = to_pari(relation_poly(k, l, lines, eps, coef3))
    U = to_pari(f1**(4*j)*f2**d1); V = to_pari((1 + rho**2)**(8*j*h)*(1 + tau**2)**(2*j*d1))
    return d1, Rp, U, V
_memo = {}
MAX_KL = 8          # the elimination is run only for k + l <= MAX_KL
MAX_SYSTEMS_SMALL = 100   # cap for k + l <= 6
MAX_SYSTEMS = 64      # cap on the number of (r1, r2, sign) systems per pair of factors
def cofactor_pairs(R1, R2, L1, L2, j, d1):
    """pairs (r1, r2) with r1 <= R1, r2 <= R2 and r1^(4j) r2^(d1) <= L1^(4j) L2^(d1) (joint bound: multiply
    |F1| <= L1 p^(d1/2) to the power 4j and |F2| <= L2 q^(d2/2) to the power d1, and use d1 d2 = 16 j h)."""
    lim = Fr(L1)**(4*j)*Fr(L2)**d1
    return [(r1, r2) for r1 in range(1, R1+1) for r2 in range(1, R2+1) if Fr(r1**(4*j)*r2**d1) <= lim]
def solve_pinched(k, l, lines, eps, F1, F2, h, j, pairs, log):
    """True if no admissible rational solution for all listed (r1, r2) and both signs."""
    d1, Rp, U, V = pinch_polys(k, l, lines, eps, F1, F2, h, j)
    for r1, r2 in pairs:
        for sgn in ((1, -1) if d1 % 2 else (1,)):
            pts = admissible_points(Rp, U, V, Fr(sgn*(r1**(4*j))*(r2**d1)))
            if pts is None: log.append(f"      r1={r1} r2={r2} sgn={sgn}: resultant identically 0, undecided"); return False
            if pts: log.append(f"      r1={r1} r2={r2} sgn={sgn}: admissible rational points {pts}: NOT closed"); return False
    return True

def cof_bound(cons, kind, expo, L, deg, cap=60):   # cap 40 -> 60: review z41 (F2, text R14)
    """smallest R such that 'cofactor >= R+1' is infeasible; None if none <= cap.  kind 'q': (R+1) q^expo <= L p^(deg/2)."""
    for R in range(1, cap+1):
        extra = ineq_q_le(expo, Fr(L)/(R+1), Fr(deg, 2)) if kind == 'q' else ineq_p_le(expo, Fr(L)/(R+1), Fr(deg, 2))
        if infeasible(cons + floor_ineqs() + [extra]) is not None: return R
    return None

def analyse(shape, k, l, data, eps, log):
    """status: 'open', or the set of methods needed, joined by '+': proof (inequalities only), C2 (the sweep),
    pinch (statement 7C-P: exact elimination).  Explicit irreducible factors are used for the first step."""
    cd = case_data(shape, k, l, data, eps)
    if cd is None: return cyc7.status(shape, k, l, data, eps)[0]
    (nq, sq, h), (npp, sp_, j), base, lines = cd
    used = set()
    for d1, L1, F1 in factor_polys(nq, sq):
        for d2, L2, F2 in factor_polys(npp, sp_):
            cons = base + [ineq_q_le(2*h, L1, Fr(d1, 2)), ineq_p_le(2*j, L2, Fr(d2, 2))]
            if infeasible(cons + floor_ineqs()) is not None or no_prime_pair(cons): continue
            if infeasible(cons + floor_ineqs() + c2_ineqs(k, l)) is not None: used.add('C2'); continue
            if d1*d2 == 16*j*h:
                R1 = cof_bound(cons, 'q', 2*h, L1, d1); R2 = cof_bound(cons, 'p', 2*j, L2, d2)
                if R1 is None or R2 is None:   # review z41 (F2): this case used to return 'open' without a log line
                    log.append(f"    {shape} k={k} l={l} {data} {eps}: pinched, deg F1 = {d1}, deg F2 = {d2}: cofactor bound above the cap (r1 <= {R1}, r2 <= {R2}): NOT COMPUTED (cap)")
                if R1 is not None and R2 is not None:
                    pairs = cofactor_pairs(R1, R2, L1, L2, j, d1)
                    nsys = len(pairs)*(2 if d1 % 2 else 1)
                    if nsys > (MAX_SYSTEMS_SMALL if k + l <= 6 else MAX_SYSTEMS) or k + l > MAX_KL:
                        log.append(f"    {shape} k={k} l={l} {data} {eps}: pinched, deg F1 = {d1}, deg F2 = {d2}, {nsys} systems: NOT COMPUTED (cap)")
                        return 'open'
                    key = (shape, k, l, data, eps, str(F1.as_expr()), str(F2.as_expr()))
                    if key not in _memo:
                        t0 = time.time()
                        _memo[key] = solve_pinched(k, l, lines, eps, F1, F2, h, j, pairs, log)
                        print(f"  [pinch] {shape} k={k} l={l} {data} {eps} degrees {d1},{d2}: {nsys} systems, {time.time()-t0:.0f} s, {'closed' if _memo[key] else 'undecided'}", file=sys.stderr, flush=True)
                    okp = _memo[key]
                    log.append(f"    {shape} k={k} l={l} {data} {eps}: pinched, deg F1 = {d1}, deg F2 = {d2}, {nsys} systems (r1 <= {R1}, r2 <= {R2}, joint bound): {'no admissible rational solution' if okp else 'UNDECIDED'}")
                    if okp: used.add('pinch'); continue
            return 'open'
    if has_exceptional(nq) or has_exceptional(npp):
        if not (exceptional_ok(nq, l) and exceptional_ok(npp, k)): return 'open'
        used.add('C2')
    return '+'.join(sorted(used)) if used else 'proof'
