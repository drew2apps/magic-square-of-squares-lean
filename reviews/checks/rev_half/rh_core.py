# Written with Claude (an AI model) for this project: program of the separate AI review REV_HALF, copied unedited below this line
# except machine paths (now <workspace>/); it ran in the review's own folder, beside files that are not in the repository.
# Written with Claude (an AI model)
# REV_HALF own implementation. python3 -I. Does not import or copy REV_SQ / SQUEEZE code.
#
# Columns 0..3 = n1, n2, n3 = n1+n2, n4 = n1-n2.  Rows 0..2 = primes p_1, p_2, p_3.
# n_x = M^2 Im(Z_x),  Z_x = prod_j u_j^K[j][x],  u_j = (pi_j/conj pi_j)^2.
#
# Row j, column x with eps = K[j][x] != 0:
#     n_x = c_j * T_x   modulo pi_j^4,   T_x = -eps * prod_{i != j} u_i^(-eps*K[i][x]),
# c_j = M^2/(2i u_j) a unit at pi_j, the same for all columns (derivation in rev_half.md 1.1).
# A "relation" is (j, m, kappa, level):  prod_{i != j} u_i^m_i = kappa  modulo pi_j^level,
# kappa a non-zero rational, m a 3-vector with m[j] = 0.
from fractions import Fraction as Fr
from math import log
import itertools

def Tmon(K, j, x):
    eps = K[j][x]
    assert eps != 0
    return (-eps, tuple(0 if i == j else -eps * K[i][x] for i in range(3)))

def ratio(K, j, num, den, kappa):
    """relation  prod_{x in num} T_x / prod_{y in den} T_y = kappa  -> (m, kappa') with signs absorbed"""
    s = 1
    m = [0, 0, 0]
    for x in num:
        sx, ex = Tmon(K, j, x)
        s *= sx
        m = [a + b for a, b in zip(m, ex)]
    for y in den:
        sy, ey = Tmon(K, j, y)
        s *= sy
        m = [a - b for a, b in zip(m, ey)]
    return (tuple(m), Fr(kappa) * s)       # s = +-1 so s = 1/s

def row_relations(K, j):
    """base relations of row j as dict name -> (m, kappa, level).  From the integer identities
       zero in n1: n3 = n2, n4 = -n2 (mod p^2);  n3*n4 = -n2^2 (mod p^4)   [n3 n4 = n1^2 - n2^2]
       zero in n2: n3 = n1, n4 =  n1 (mod p^2);  n3*n4 =  n1^2 (mod p^4)
       zero in n3: n2 = -n1, n4 = 2 n1 (mod p^2);  n4^2 = -4 n1 n2 (mod p^4)  [n4^2 = n3^2 - 4 n1 n2]
       zero in n4: n2 =  n1, n3 = 2 n1 (mod p^2);  n3^2 =  4 n1 n2 (mod p^4)  [n3^2 = n4^2 + 4 n1 n2]"""
    zs = [x for x in range(4) if K[j][x] == 0]
    if not zs:
        return {}
    assert len(zs) == 1
    c = zs[0]
    R = {}
    if c == 0:
        R['b1'] = ratio(K, j, [2], [1], 1) + (2,)
        R['b2'] = ratio(K, j, [3], [1], -1) + (2,)
        R['prod4'] = ratio(K, j, [2, 3], [1, 1], -1) + (4,)
    elif c == 1:
        R['b1'] = ratio(K, j, [2], [0], 1) + (2,)
        R['b2'] = ratio(K, j, [3], [0], 1) + (2,)
        R['prod4'] = ratio(K, j, [2, 3], [0, 0], 1) + (4,)
    elif c == 2:
        R['b1'] = ratio(K, j, [1], [0], -1) + (2,)
        R['half'] = ratio(K, j, [3], [0], 2) + (2,)
        R['quart4'] = ratio(K, j, [3, 3], [0, 1], -4) + (4,)
    else:
        R['b1'] = ratio(K, j, [1], [0], 1) + (2,)
        R['half'] = ratio(K, j, [2], [0], 2) + (2,)
        R['quart4'] = ratio(K, j, [2, 2], [0, 1], 4) + (4,)
    return R

def mul(r1, r2, a=1, b=1):
    (m1, k1, l1), (m2, k2, l2) = r1, r2
    return (tuple(a * x + b * y for x, y in zip(m1, m2)), k1 ** a * k2 ** b, min(l1, l2))

def relation_family(K, j, R=3, use_half=True, use_level4=False, half_level=2, bin_level=2):
    """all relations of row j used for inequalities: (tag, m, kappa, level)"""
    base = row_relations(K, j)
    out = []
    if not base:
        return out
    if 'b2' in base:                      # corner zero: rank-2 lattice at level 2
        for a in range(-R, R + 1):
            for b in range(-R, R + 1):
                if (a, b) == (0, 0) or (a, b) < (0, 0):
                    continue
                m, k, l = mul(base['b1'], base['b2'], a, b)
                out.append(('bin', m, k, min(l, bin_level)))
        if use_level4:
            for a in range(1, R + 1):
                m, k, l = base['prod4']
                out.append(('prod4', tuple(a * x for x in m), k ** a, 4))
    else:                                 # edge zero
        for a in range(1, R + 1):
            m, k, l = base['b1']
            out.append(('bin', tuple(a * x for x in m), k ** a, min(l, bin_level)))
        if use_half:
            for a in range(-R, R + 1):
                m, k, l = mul(base['half'], base['b1'], 1, a)
                out.append(('half', m, k, min(l, half_level)))
        if use_level4:
            m, k, l = base['quart4']
            out.append(('quart4', m, k, 4))
    return out

# ---- inequalities:  sum_i coef_i L_i <= c2*log2 + c3*log3 ,  L_i = log p_i ----
class Contradiction(Exception):
    pass

def inequality(j, m, kappa, level):
    """returns (coef (3 Fractions), c2, c3, kind) or raises Contradiction if the relation is impossible
       for every prime p_j >= 5 (then the orbit has no solution at all)"""
    am = [abs(x) for x in m]
    coef = [Fr(0)] * 3
    coef[j] = Fr(level)
    k = Fr(kappa)
    if abs(k) == 1:
        if not any(am):
            if k == -1:
                raise Contradiction('1 = -1')
            return None                      # trivial
        if k == 1 and all(x % 2 == 0 for x in am):
            for i in range(3):
                coef[i] -= Fr(am[i], 4)
            return (coef, Fr(1, 2), Fr(0), 'Z+even')
        for i in range(3):
            coef[i] -= Fr(am[i], 2)
        return (coef, Fr(0) if k == 1 else Fr(1, 2), Fr(0), 'Z+' if k == 1 else 'Z-')
    if abs(k) in (2, Fr(1, 2)):
        # pi_j^level | G = 2 B^2 -+ conj(B)^2 (or the same with B, conj B exchanged), 0 < N(G) < 9 N(B)^2
        if not any(am):
            raise Contradiction('1 = +-2 or +-1/2 mod p_j, p_j >= 5')
        for i in range(3):
            coef[i] -= Fr(2 * am[i])
        return (coef, Fr(0), Fr(2), 'H')
    if abs(k) in (4, Fr(1, 4)):
        # pi_j^level | (2B - s conj B)(2B + s conj B), s^2 = +-1, factors coprime at pi_j, 0 < N < 9 N(B)
        if not any(am):
            if level >= 2:
                raise Contradiction('1 = +-4 mod p_j^2')
            return None
        for i in range(3):
            coef[i] -= Fr(am[i])
        return (coef, Fr(0), Fr(2), 'Q')
    raise ValueError(kappa)

def orbit_system(K, R=3, use_half=True, use_level4=False, half_level=2, bin_level=2, mod8=True):
    """returns (ineqs, lbs).  ineqs: list of dict(row, tag, m, kappa, level, coef, c2, c3, kind);
       lbs: lower bounds for p_i (5, or 17 for a row with an edge zero when mod8)."""
    ineqs = []
    lbs = [5, 5, 5]
    for j in range(3):
        zs = [x for x in range(4) if K[j][x] == 0]
        if zs and zs[0] >= 2 and mod8 and use_half:
            lbs[j] = 17
        for (tag, m, kappa, level) in relation_family(K, j, R, use_half, use_level4, half_level, bin_level):
            q = inequality(j, m, kappa, level)       # may raise Contradiction
            if q is None:
                continue
            coef, c2, c3, kind = q
            ineqs.append(dict(row=j, tag=tag, m=list(m), kappa=str(kappa), level=level,
                              coef=coef, c2=c2, c3=c3, kind=kind))
    return ineqs, lbs

def check_certificate(ineqs_used, weights, lbs):
    """exact: weights >= 0, w = sum y*coef >= 0 componentwise, and
       2^(sum y c2) * 3^(sum y c3) < prod lb_i^(w_i)  (integers after clearing denominators)"""
    ys = [Fr(w) for w in weights]
    if any(y < 0 for y in ys) or not any(y > 0 for y in ys):
        return False
    w = [sum(y * q['coef'][i] for y, q in zip(ys, ineqs_used)) for i in range(3)]
    if any(x < 0 for x in w):
        return False
    e2 = sum(y * q['c2'] for y, q in zip(ys, ineqs_used))
    e3 = sum(y * q['c3'] for y, q in zip(ys, ineqs_used))
    e5 = sum(y * Fr(q.get('c5', 0)) for y, q in zip(ys, ineqs_used))
    D = 1
    for f in [e2, e3, e5] + w:
        D = D * f.denominator // __import__('math').gcd(D, f.denominator)
    lhs = 2 ** int(e2 * D) * 3 ** int(e3 * D) * 5 ** int(e5 * D)
    rhs = 1
    for i in range(3):
        rhs *= lbs[i] ** int(w[i] * D)
    return lhs < rhs

def find_certificate(ineqs, lbs):
    """float LP for the weights, then exact check.  Returns (idx list, weights as Fractions) or None"""
    import numpy as np
    from scipy.optimize import linprog
    if not ineqs:
        return None
    n = len(ineqs)
    A = np.array([[float(c) for c in q['coef']] for q in ineqs])            # n x 3
    b = np.array([float(q['c2']) * log(2) + float(q['c3']) * log(3) + float(q.get('c5', 0)) * log(5) for q in ineqs])
    lb = np.array([log(x) for x in lbs])
    # minimise  y.b - (y^T A).lb   s.t.  y >= 0, y^T A >= 0, sum y = 1
    cost = b - A.dot(lb)
    res = linprog(cost, A_ub=-A.T, b_ub=np.zeros(3), A_eq=np.ones((1, n)), b_eq=[1.0],
                  bounds=[(0, None)] * n, method='highs-ds')
    if res.status != 0 or res.fun >= -1e-9:
        return None
    y = res.x
    idx = [k for k in range(n) if y[k] > 1e-9]
    for den in (60, 5040, 10 ** 6, 10 ** 9):
        ys = [Fr(float(y[k])).limit_denominator(den) for k in idx]
        if check_certificate([ineqs[k] for k in idx], ys, lbs):
            return idx, ys
    # fall back: exact rational solve on the support (w_i = 0 on the tight coordinates)
    return ('FLOAT-ONLY', idx, [float(y[k]) for k in idx])

def feasible_point(ineqs, lbs):
    """a real point L satisfying all inequalities (shows that no certificate of this kind exists)"""
    import numpy as np
    from scipy.optimize import linprog
    A = np.array([[float(c) for c in q['coef']] for q in ineqs]) if ineqs else np.zeros((0, 3))
    b = np.array([float(q['c2']) * log(2) + float(q['c3']) * log(3) + float(q.get('c5', 0)) * log(5) for q in ineqs])
    res = linprog(np.ones(3), A_ub=A if len(A) else None, b_ub=b if len(A) else None,
                  bounds=[(log(x), None) for x in lbs], method='highs-ds')
    if res.status == 0:
        return [float(v) for v in res.x]
    return None
