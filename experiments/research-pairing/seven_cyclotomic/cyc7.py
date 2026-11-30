"""Written by an AI model, not read by a person.

Library for seven_cyclotomic: seven-square configurations with centre root p^k q^l, the size inequalities that
Theorem FC gives at both primes, with the cyclotomic refinement of the first step (7C-A), and exact (rational)
certificates of infeasibility.

Lines are (m, n), |m| <= k, |n| <= l, deviation x(m, n) = p^(2(k-|m|)) q^(2(l-|n|)) Im(Pi_m Sigma_n), Pi_m = pi^(4m) or
conj(pi)^(4|m|), Sigma_n likewise.  A configuration: three lines, signs (1, e2, e3), e1 x1 + e2 x2 + e3 x3 = 0.
Shapes (primitive at both primes): 2a = [(k, l), (k, -l), (m, n)];  2b = [(k, l), (k, n2), (m3, l)], |n2| < l, |m3| < k.

An inequality is a tuple (a, b, K): it means  a*log p + b*log q <= log K  (a, b Fractions, K a positive Fraction).
"""
from fractions import Fraction as Fr
from math import gcd
from itertools import combinations
from sympy import cyclotomic_poly, Symbol, totient, divisors

_z = Symbol('z')
_L1 = {}
def l1_cyclo(m):
    """sum of |coefficients| of the cyclotomic polynomial Phi_m (m odd)."""
    if m not in _L1:
        _L1[m] = sum(abs(int(c)) for c in cyclotomic_poly(m, _z, polys=True).all_coeffs())
    return _L1[m]

def factors_binomial(n, sign):
    """Irreducible factors over Q(i) of X^n - sign*Y^n (sign = +1: X^n - Y^n; sign = -1: X^n + Y^n), as a list of
    (d, degree, L1): d the order of the roots of unity, degree = phi(d) if 4 does not divide d, phi(d)/2 otherwise
    (then there are two factors), L1 = sum of absolute values of the coefficients = L1 of Phi_(odd part of d)."""
    if sign == 1: ds = divisors(n)
    else: ds = [d for d in divisors(2*n) if n % d]
    out = []
    for d in ds:
        odd = d
        while odd % 2 == 0: odd //= 2
        L = 2 if odd == 1 else l1_cyclo(odd)
        ph = int(totient(d))
        if d % 4 == 0: out += [(d, ph//2, L), (d, ph//2, L)]
        else: out.append((d, ph, L))
    return out

def distinct_factors(n, sign):
    """distinct (degree, L1) pairs, keeping for each degree the largest L1 (the others give weaker constraints)."""
    best = {}
    for d, deg, L in factors_binomial(n, sign):
        best[deg] = max(best.get(deg, 0), L)
    return sorted(best.items())

# ---------------------------------------------------------------- inequalities
def ineq_q_le(a, K, b):   # q^a <= K p^b
    return (Fr(-b), Fr(a), Fr(K))
def ineq_p_le(a, K, b):   # p^a <= K q^b
    return (Fr(a), Fr(-b), Fr(K))

SQRT2 = Fr(14143, 10000)      # an upper bound for sqrt(2)
def old_step(n, s):
    """Round-10 Lemma A (no cyclotomic factorisation), valid for every prime: if a prime power r^e (r odd) divides
    the value of X^n - s Y^n at (pi, conj pi), n even, then r^e <= K * N(pi)^b with (K, b) returned here."""
    if s == -1: return (SQRT2, Fr(n, 4))
    if n % 4 == 0: return (SQRT2, Fr(n, 8))
    return (Fr(1), Fr(n, 4))

def constraints(shape, k, l, data, eps):
    """List of alternatives; each alternative is a list of inequalities valid for a configuration of that support and
    sign pattern, under the side conditions q does not divide n_q, p does not divide n_p (returned as well).
    shape '2a': data = (m, n) third line; shape '2b': data = (n2, m3).  eps = (1, e2, e3)."""
    e2, e3 = eps[1], eps[2]
    base = []; altq = [None]; altp = [None]; nq = npp = 1
    if shape == '2a':
        m, n = data; j = k - abs(m); h = l - abs(n)
        # at q: kappa = pi^(4k) - e2 conj(pi)^(4k);  at p: kappa' = sigma^(4l) + e2 conj(sigma)^(4l)
        if h >= 1:
            nq = 4*k
            altq = [ineq_q_le(2*h, L, Fr(deg, 2)) for deg, L in distinct_factors(4*k, e2)]
            K, b = old_step(4*k, e2); base.append(ineq_q_le(2*h, K, b))
            if l - h >= 1: base.append(ineq_q_le(2*(l-h), 3, 2*k))
        else:
            base.append(ineq_q_le(2*l, 3, 2*k))                       # Step A at q
        if j >= 1:
            npp = 4*l
            altp = [ineq_p_le(2*j, L, Fr(deg, 2)) for deg, L in distinct_factors(4*l, -e2)]
            K, b = old_step(4*l, -e2); base.append(ineq_p_le(2*j, K, b))
            if k - j >= 1: base.append(ineq_p_le(2*(k-j), 3, 2*l))
        else:
            base.append(ineq_p_le(2*k, 3, 2*l))                       # Step A at p
    else:
        n2, m3 = data; h = l - abs(n2); j = k - abs(m3)
        t = j if m3 >= 0 else 2*k - j          # kappa_q = pi^(..) (pi^(2t) + e3 conj(pi)^(2t))
        s = h if n2 >= 0 else 2*l - h          # kappa_p = sigma^(..) (sigma^(2s) + e2 conj(sigma)^(2s))
        nq = 2*t; npp = 2*s
        altq = [ineq_q_le(2*h, L, Fr(deg, 2)) for deg, L in distinct_factors(2*t, -e3)]
        altp = [ineq_p_le(2*j, L, Fr(deg, 2)) for deg, L in distinct_factors(2*s, -e2)]
        K, b = old_step(2*t, -e3); base.append(ineq_q_le(2*h, K, b))
        K, b = old_step(2*s, -e2); base.append(ineq_p_le(2*j, K, b))
        if l - h >= 1: base.append(ineq_q_le(2*(l-h), 3, 2*k))
        if k - j >= 1: base.append(ineq_p_le(2*(k-j), 3, 2*l))
    alts = []
    for aq in altq:
        for ap in altp:
            alts.append(base + [c for c in (aq, ap) if c is not None])
    return alts, nq, npp

# ---------------------------------------------------------------- exact infeasibility
def _pow_lt_one(pairs):
    """pairs: list of (K, lam) with K positive Fraction, lam positive Fraction; is prod K^lam < 1 ?  exact."""
    D = 1
    for _, lam in pairs: D = D*lam.denominator//gcd(D, lam.denominator)
    num = 1; den = 1
    for K, lam in pairs:
        e = int(lam*D)
        num *= K.numerator**e; den *= K.denominator**e
    return num < den

def infeasible(cons):
    """Exact Farkas certificate for the system a_i x + b_i y <= log K_i (x = log p, y = log q): returns a list of
    (index, multiplier) with multipliers >= 0, sum lam a = 0, sum lam b = 0, prod K^lam < 1, or None."""
    n = len(cons)
    for r in (2, 3):
        for idx in combinations(range(n), r):
            sub = [cons[i] for i in idx]
            if r == 2:
                (a1, b1, K1), (a2, b2, K2) = sub
                # lam1 (a1, b1) + lam2 (a2, b2) = 0
                if a1*b2 - a2*b1 != 0: continue
                if (a1, b1) == (0, 0) or (a2, b2) == (0, 0): continue
                if a1 != 0: lam = (-a2/a1, Fr(1)) if -a2/a1 > 0 else None
                else: lam = (-b2/b1, Fr(1)) if -b2/b1 > 0 else None
                if lam is None: continue
                if _pow_lt_one([(K1, lam[0]), (K2, lam[1])]): return list(zip(idx, lam))
            else:
                (a1, b1, K1), (a2, b2, K2), (a3, b3, K3) = sub
                # solve lam1 v1 + lam2 v2 = -v3 (lam3 = 1)
                det = a1*b2 - a2*b1
                if det == 0: continue
                l1 = (-a3*b2 + a2*b3)/det; l2 = (-a1*b3 + a3*b1)/det
                if l1 <= 0 or l2 <= 0: continue
                if _pow_lt_one([(K1, l1), (K2, l2), (K3, Fr(1))]): return [(idx[0], l1), (idx[1], l2), (idx[2], Fr(1))]
    return None

C2_BOUND = 10**9
def floor_ineqs():
    return [(Fr(-1), Fr(0), Fr(1, 5)), (Fr(0), Fr(-1), Fr(1, 5))]          # p >= 5, q >= 5
def c2_ineqs(k, l):
    return [(Fr(-k), Fr(0), Fr(1, C2_BOUND)), (Fr(0), Fr(-l), Fr(1, C2_BOUND))]   # p^k >= 10^9, q^l >= 10^9

def exceptional_ok(n_index, expo):
    """primes r = 1 mod 4 dividing the index n: the cyclotomic step does not apply to them; they are closed by (C2)
    if r^expo <= 10^9.  Returns True if all such primes are covered."""
    r = 5
    while r <= n_index:
        if n_index % r == 0 and r % 4 == 1 and all(r % d for d in range(2, int(r**0.5)+1)):
            if r**expo > C2_BOUND: return False
        r += 4
    return True
def has_exceptional(n_index):
    return any(n_index % r == 0 and all(r % d for d in range(2, int(r**0.5)+1)) for r in range(5, n_index+1, 4))

PRIMES_1MOD4 = [r for r in range(5, 200, 4) if all(r % d for d in range(2, int(r**0.5)+1))]
PSTAR = 200
def holds(c, p, q):
    """exact test of a*log p + b*log q <= log K at integers p, q."""
    a, b, K = c
    D = a.denominator*b.denominator//gcd(a.denominator, b.denominator)
    ea, eb = int(a*D), int(b*D)
    num = K.numerator**D; den = K.denominator**D          # p^ea q^eb <= (num/den)
    if ea >= 0: den *= p**ea
    else: num *= p**(-ea)
    if eb >= 0: den *= q**eb
    else: num *= q**(-eb)
    return den <= num
def no_prime_pair(cons):
    """True if no pair of distinct primes p, q = 1 mod 4 satisfies all inequalities: p >= 200 infeasible, for each
    prime p0 < 200 'q >= 200' infeasible, and the pairs below 200 are tested exactly."""
    big_p = [(Fr(-1), Fr(0), Fr(1, PSTAR))]; big_q = [(Fr(0), Fr(-1), Fr(1, PSTAR))]
    if infeasible(cons + floor_ineqs() + big_p) is None: return False
    for p0 in PRIMES_1MOD4:
        fix = [(Fr(1), Fr(0), Fr(p0)), (Fr(-1), Fr(0), Fr(1, p0))]
        if infeasible(cons + fix + big_q) is None: return False
        for q0 in PRIMES_1MOD4:
            if q0 != p0 and all(holds(c, p0, q0) for c in cons): return False
    return True

def status(shape, k, l, data, eps):
    """'proof' : every alternative is infeasible with p, q >= 5, or has no pair of primes = 1 mod 4 (exact check of
                 the inequalities on primes below 200 and infeasibility beyond); no relation is evaluated;
       'C2'    : every alternative is infeasible together with p^k >= 10^9 and q^l >= 10^9 (so (C2) closes it);
       'open'  : otherwise.   The side conditions (q | n_q or p | n_p) are handled by the caller."""
    alts, nq, npp = constraints(shape, k, l, data, eps)
    st = 'proof'
    for cons in alts:
        if infeasible(cons + floor_ineqs()) is not None: continue
        if no_prime_pair(cons): continue
        if infeasible(cons + floor_ineqs() + c2_ineqs(k, l)) is not None: st = 'C2'; continue
        return 'open', nq, npp
    # primes dividing the index: the refined step is not proved for them; (C2) covers them when the prime power is small
    if has_exceptional(nq) or has_exceptional(npp):
        if not (exceptional_ok(nq, l) and exceptional_ok(npp, k)): return 'open', nq, npp
        st = 'C2'
    return st, nq, npp
