# Written with Claude (an AI model) for this project: program of the separate AI review REV_SQ, copied unedited below this line
# except machine paths (now <workspace>/); it ran in the review's own folder, beside files that are not in the repository.
# REV_SQ core: independent re-derivation of SQUEEZE section 3 (Lemma I, Z, Z', Proposition Q).
# Written from the statement of the problem only; none of SQUEEZE's code is imported or copied.
# Run with python3 -I.
import json, itertools, math
from fractions import Fraction as Fr

PAT = "<workspace>/pattern/m3_table.json"
STALE_CLOSED = {(1, 1, 1, 1), (1, 1, 2, 2), (2, 2, 1, 1)}   # closed in pattern.md final, still "OPEN" in the json

def load_orbits():
    """all 356 representatives with PATTERN's final status (open True/False)."""
    d = json.load(open(PAT))
    out = []
    for c in d:
        mu = tuple(c["mu"]); st = c["status"][0]
        is_open = st.startswith("OPEN") and mu not in STALE_CLOSED
        for K in c["K"]:
            out.append(dict(mu=mu, coset=c["coset"], K=tuple(tuple(r) for r in K), open=is_open))
    return out

# relations: (columns, lambda) meaning sum_a lambda_a * Im Z_a = 0
E1 = ((0, 1, 2), (1, 1, -1))     # Im Z1 + Im Z2 - Im Z3 = 0
E2 = ((0, 1, 3), (1, -1, -1))    # Im Z1 - Im Z2 - Im Z4 = 0

def leading_terms(K, j, rel):
    """u_j * sum_a lambda_a (Z_a - 1/Z_a) reduced modulo pi_j^2 (v(u_j) = 2, the other blocks are units):
    Z_a = u_j^eps * R_a.  u_j*(Z_a - 1/Z_a) = u_j^(1+eps) R_a - u_j^(1-eps) R_a^-1.
    Keep the terms with exponent 0 of u_j; exponent 1 (eps = 0) and exponent 2 vanish modulo pi_j^2.
    Returns dict {exponent vector over the rows i != j : integer coefficient}."""
    cols, lam = rel
    others = [i for i in range(len(K)) if i != j]
    terms = {}
    for a, l in zip(cols, lam):
        eps = K[j][a]
        R = tuple(K[i][a] for i in others)
        Rinv = tuple(-x for x in R)
        # term  +l * u_j^(1+eps) * R     and   -l * u_j^(1-eps) * R^-1
        if 1 + eps == 0:
            terms[R] = terms.get(R, 0) + l
        if 1 - eps == 0:
            terms[Rinv] = terms.get(Rinv, 0) - l
    return {e: c for e, c in terms.items() if c != 0}

def norm_binomial(m, s):
    """(m, s) ~ (-m, s): make the first non-zero entry positive."""
    for x in m:
        if x > 0: return (tuple(m), s)
        if x < 0: return (tuple(-y for y in m), s)
    return (tuple(m), s)

def row_binomials(K, j):
    """binomials at row j: list of (m, s), m over the rows i != j (in increasing i), meaning
       prod_{i != j} u_i^{m_i} == s (mod pi_j^2).  Also returns flags for degenerate cases."""
    out = []; contradiction = False
    for rel in (E1, E2):
        cols, lam = rel
        zeros = [a for a in cols if K[j][a] == 0]
        if not zeros:
            continue
        t = leading_terms(K, j, rel)
        # with one zero among the three columns there are two leading terms before merging
        if len(t) == 2:
            (e1, c1), (e2, c2) = t.items()
            assert abs(c1) == 1 and abs(c2) == 1
            m = tuple(x - y for x, y in zip(e1, e2)); s = -c1 * c2
            out.append(norm_binomial(m, s))
        elif len(t) == 1:
            # the two monomials coincide and add up: 2*X == 0 mod pi_j: impossible
            contradiction = True
        elif len(t) == 0:
            pass   # they cancel identically: no information
        else:
            raise RuntimeError("unexpected")
    return out, contradiction

def formula_binomials(K, j):
    """SQUEEZE's stated closed formula, for comparison with row_binomials (my derivation)."""
    out = []
    others = [i for i in range(len(K)) if i != j]
    for cols, lam in (E1, E2):
        z = [a for a in cols if K[j][a] == 0]
        if len(z) != 1: continue
        (a, la), (b, lb) = [(x, l) for x, l in zip(cols, lam) if x != z[0]]
        ea, eb = K[j][a], K[j][b]
        m = tuple(-ea * K[i][a] + eb * K[i][b] for i in others)
        s = -(la * ea) * (lb * eb)
        out.append(norm_binomial(m, s))
    return out

def lattice(binoms, R):
    """all integer combinations with coefficients in [-R, R] of the binomials of ONE row (same modulus)."""
    res = {}
    if not binoms: return res
    for coef in itertools.product(range(-R, R + 1), repeat=len(binoms)):
        if not any(coef): continue
        m = [0] * len(binoms[0][0]); s = 1
        for c, (bm, bs) in zip(coef, binoms):
            for t in range(len(m)): m[t] += c * bm[t]
            if c % 2: s *= bs
        key = norm_binomial(tuple(m), s)
        res.setdefault(key, coef)
    return res

LOG2 = math.log(2.0); LOG5 = math.log(5.0)

def inequality(j, others, m, s, level):
    """Lemma Z (level 1) / Z' (level 2).  Returns (coef over L1..L3 as Fractions, a, strict) meaning
          sum_i coef_i * L_i  <=  a * log 2      (strict if strict)
       s = +1, not all m even : level*L_j <  sum |m_i|/2 L_i
       s = +1, all m even     : level*L_j <= (1/2)log2 + sum |m_i|/4 L_i
       s = -1                 : level*L_j <= (1/2)log2 + sum |m_i|/2 L_i
       (m = 0 is handled by the caller)."""
    coef = [Fr(0)] * 3
    coef[j] += level
    if s == 1 and all(x % 2 == 0 for x in m):
        for i, x in zip(others, m): coef[i] -= Fr(abs(x), 4)
        return coef, Fr(1, 2), False
    if s == 1:
        for i, x in zip(others, m): coef[i] -= Fr(abs(x), 2)
        return coef, Fr(0), True
    for i, x in zip(others, m): coef[i] -= Fr(abs(x), 2)
    return coef, Fr(1, 2), False

def system(K, level, R=3):
    """all inequalities of the orbit: list of dict(j, m, s, coef, a, strict), plus an 'outright' flag
       (a combination reading 1 == -1, or two coinciding leading monomials)."""
    ineqs = []; outright = False
    for j in range(3):
        others = [i for i in range(3) if i != j]
        b, contra = row_binomials(K, j)
        assert sorted(b) == sorted(formula_binomials(K, j)) or contra, (K, j, b, formula_binomials(K, j))
        if contra: outright = True
        for (m, s), coefc in lattice(b, R).items():
            if not any(m):
                if s == -1: outright = True
                continue
            coef, a, strict = inequality(j, others, m, s, level)
            ineqs.append(dict(j=j, m=m, s=s, coef=coef, a=a, strict=strict, comb=coefc))
    return ineqs, outright

def pow_cmp(A, Z):
    """sign of  A*log 2 - Z*log 5  for rationals A, Z, exactly."""
    den = A.denominator * Z.denominator // math.gcd(A.denominator, Z.denominator)
    P = int(A * den); Q = int(Z * den)
    # compare 2^P with 5^Q
    lhs_num = 2 ** P if P >= 0 else 1; lhs_den = 1 if P >= 0 else 2 ** (-P)
    rhs_num = 5 ** Q if Q >= 0 else 1; rhs_den = 1 if Q >= 0 else 5 ** (-Q)
    x = lhs_num * rhs_den; y = rhs_num * lhs_den
    return (x > y) - (x < y)

def verify_farkas(ineqs, y):
    """y: dict index -> Fraction >= 0.  Sum of y_k * (coef_k . L <= a_k log 2) gives  w . L <= A log 2.
       If w >= 0 then w . L >= (sum w) log 5.  Contradiction iff (sum w) log 5 > A log 2,
       or equality with a strict inequality of positive weight.  Exact."""
    w = [Fr(0)] * 3; A = Fr(0); strict = False
    for k, yk in y.items():
        if yk < 0: return False, "negative weight"
        if yk == 0: continue
        for t in range(3): w[t] += yk * ineqs[k]["coef"][t]
        A += yk * ineqs[k]["a"]; strict = strict or ineqs[k]["strict"]
    if any(x < 0 for x in w): return False, "w has a negative entry %s" % (w,)
    c = pow_cmp(A, sum(w))            # sign of A log2 - (sum w) log5
    if c < 0 or (c == 0 and strict):
        return True, dict(w=[str(x) for x in w], A=str(A), W=str(sum(w)),
                          margin=float(sum(w)) * LOG5 - float(A) * LOG2)
    return False, "no contradiction: A=%s, sum w=%s" % (A, sum(w))

def solve_exact(rows, rhs):
    """solve square/overdetermined rational linear system by Gaussian elimination; None if singular/inconsistent."""
    n = len(rows[0]); M = [list(r) + [b] for r, b in zip(rows, rhs)]
    piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: return None
        M[r], M[p] = M[p], M[r]
        M[r] = [x / M[r][c] for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]; M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        piv.append(c); r += 1
    for i in range(r, len(M)):
        if M[i][n] != 0: return None
    return [M[i][n] for i in range(n)]

def decide(ineqs):
    """float LP for a Farkas vector, then an exact certificate.  Returns ('closed', cert) / ('open', point) / ('unverified', msg)."""
    import numpy as np
    from scipy.optimize import linprog
    n = len(ineqs)
    if n == 0: return "open", [LOG5] * 3
    C = np.array([[float(x) for x in q["coef"]] for q in ineqs])   # n x 3
    a = np.array([float(q["a"]) * LOG2 for q in ineqs])
    # primal feasibility: C L <= a - tiny for strict, L >= log 5
    bub = a - np.array([1e-9 if q["strict"] else 0.0 for q in ineqs])
    pr = linprog(c=[1, 1, 1], A_ub=C, b_ub=bub, bounds=[(LOG5, None)] * 3, method="highs")
    # dual: maximise t = (sum_i w_i) log5 - y.a  subject to w = C^T y >= 0, y >= 0, sum y = 1
    obj = -(C.sum(axis=1) * LOG5 - a)
    du = linprog(c=obj, A_ub=-C.T, b_ub=np.zeros(3), A_eq=np.ones((1, n)), b_eq=[1.0],
                 bounds=[(0, None)] * n, method="highs-ds")
    if du.status == 0 and -du.fun > 1e-9:
        y = du.x; S = [k for k in range(n) if y[k] > 1e-9]
        w = C.T @ y; T = [t for t in range(3) if abs(w[t]) < 1e-9]
        cand = []
        # exact vertex: w_t = 0 for t in T, sum y = 1
        rows = [[ineqs[k]["coef"][t] for k in S] for t in T] + [[Fr(1)] * len(S)]
        sol = solve_exact(rows, [Fr(0)] * len(T) + [Fr(1)]) if len(rows) >= len(S) else None
        if sol is not None: cand.append(dict(zip(S, sol)))
        cand.append({k: Fr(float(y[k])).limit_denominator(10 ** 4) for k in S})
        for yy in cand:
            ok, info = verify_farkas(ineqs, yy)
            if ok:
                return "closed", dict(y={k: str(v) for k, v in yy.items()}, info=info,
                                      used=[(ineqs[k]["j"], ineqs[k]["m"], ineqs[k]["s"]) for k in yy if yy[k] != 0])
        return "unverified", "float dual says infeasible (t=%.4g) but no exact certificate" % (-du.fun)
    if pr.status == 0:
        return "open", [float(x) for x in pr.x]
    return "unverified", "primal status %s, dual status %s fun %s" % (pr.status, du.status, du.fun)

def gauss_prime(p):
    """(x, y) with x^2 + y^2 = p, x odd, y even, x, y > 0."""
    for x in range(1, int(math.isqrt(p)) + 1, 2):
        y2 = p - x * x; y = math.isqrt(y2)
        if y * y == y2: return (x, y)
    raise ValueError(p)

def primes1mod4(lo, hi):
    out = []
    for n in range(max(lo, 5), hi):
        if n % 4 == 1 and all(n % d for d in range(3, int(math.isqrt(n)) + 1, 2)): out.append(n)
    return out

def gmul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def gconj(a): return (a[0], -a[1])
def gpow(a, e):
    r = (1, 0)
    for _ in range(e): r = gmul(r, a)
    return r
