#!/usr/bin/env python3
"""
orbi_affine.py -- upper bounds h_T(m) for the chi_T-part of H^0(V^sm, S^m Omega), V the surface of 3x3 magic
squares of squares, V^sm its smooth locus (V minus the 256 nodes), for every even set T of the nine cells.

Written by an AI model (Claude, session w3), not read by a person.  Independent second implementation, written
from the prose of PROOF.md (section 2) only; it does not import, copy or adapt experiments/genus2/q5/orbi_count.py.

Model (PROOF.md, Lemma 2.3 and Proposition 2.4).  Chart E = 1 of P^2 = {(E : alpha : beta)}, a = alpha/E,
b = beta/E; cell c = (i, j), affine form L_c = 1 + i a + j b (c != 00); the centre line E = 0 is the line at
infinity.  A chi_T-section is eta = phi_T * pi^* theta with theta = sum_k f_k da^(m-k) db^k, f_k = F_k / P,
P = prod_{c != 00} L_c^(e_c), e_c = floor((m + eps_c)/2), eps_c = [c in T], F_k polynomials of degree <= Dg,
Dg = deg P - m - ceil((|T| - eps_00 - m)/2).  Conditions (all necessary, and together sufficient):
  (L_c)  c != 00, adapted frame (dt, ds), t = L_c: the coefficient G_{c,k} of dt^(m-k) ds^k of P*theta is
         divisible by L_c^(e_c - floor((m - k + eps_c)/2));
  (L_00) u = 1/a, v = b/a: S_k(u, v) = sum_{j >= k} C(j, k) v^(j-k) Ftilde_j(u, v), Ftilde_j = u^Dg F_j(1/u, v/u),
         is divisible by u^rho_k, rho_k = ceil((|T| - eps_00 - m + k)/2) - k + 2m + Dg - deg P.
The dimension of the solution space over Q is h_T(m) (exactly, by Proposition 2.4); here it is computed as
(number of unknowns) - (rank of the condition matrix modulo a prime p).  rank_p <= rank_Q for an integer matrix,
so the printed number is an upper bound for h_T(m) for any prime p; a printed 0 proves h_T(m) = 0.

Usage:  python3 orbi_affine.py m [prime] [--exact]     (m = 2, 3, 4, ...; default prime 1000000007;
        --exact: rank over Q with fractions, feasible for m <= 3)
        python3 orbi_affine.py controls                 (omega_3, omega_4 in the kernel, exact over Q)
"""
import sys
import itertools
from fractions import Fraction
from math import comb
from multiprocessing import Pool

CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]          # index 0..8; (0,0) is index 4
AFF = [c for c in CELLS if c != (0, 0)]


def even_sets():
    out = []
    for mask in range(1 << 9):
        if bin(mask).count("1") % 2 == 0:
            out.append(frozenset(CELLS[n] for n in range(9) if mask >> n & 1))
    return out


# ---------- polynomial helpers (dicts {(p, q): coeff}) ----------
def pmul(A, B):
    C = {}
    for (p1, q1), x in A.items():
        for (p2, q2), y in B.items():
            k = (p1 + p2, q1 + q2)
            C[k] = C.get(k, 0) + x * y
    return {k: v for k, v in C.items() if v != 0}


def ppow(A, n):
    R = {(0, 0): 1}
    for _ in range(n):
        R = pmul(R, A)
    return R


_sub_cache = {}


def mono_in_ts(c, p, q):
    """a^p b^q written in the coordinates (t, s) adapted to the affine cell line c: dict {(x, y): coeff} for t^x s^y."""
    key = (c, p, q)
    if key in _sub_cache:
        return _sub_cache[key]
    i, j = c
    if j != 0:   # s = a, t = 1 + i a + j b  =>  a = s, b = j (t - 1 - i s)    (j = +-1, 1/j = j)
        A = {(0, 1): 1}
        B = {(1, 0): j, (0, 0): -j, (0, 1): -j * i}
    else:        # j = 0, i = +-1: s = b, t = 1 + i a  =>  a = i (t - 1), b = s
        A = {(1, 0): i, (0, 0): -i}
        B = {(0, 1): 1}
    R = pmul(ppow(A, p), ppow(B, q))
    _sub_cache[key] = R
    return R


def setup(m, T):
    eps = {c: (1 if c in T else 0) for c in CELLS}
    e = {c: (m + eps[c]) // 2 for c in AFF}
    degP = sum(e.values())
    nT = len(T)
    mu = -((-(nT - eps[(0, 0)] - m)) // 2)           # ceil
    Dg = degP - m - mu
    return eps, e, degP, Dg


def conditions(m, T):
    """Return (n_unknowns, rows); each row a dict {index: integer coefficient}."""
    eps, e, degP, Dg = setup(m, T)
    if Dg < 0:
        return 0, []
    monos = [(p, q) for p in range(Dg + 1) for q in range(Dg + 1 - p)]
    idx = {}
    for k in range(m + 1):
        for pq in monos:
            idx[(k, pq)] = len(idx)
    rows = []
    # (L_c), c != 00
    for c in AFF:
        i, j = c
        for kk in range(m + 1):                  # coefficient of dt^(m-kk) ds^kk
            r = e[c] - (m - kk + eps[c]) // 2
            if r <= 0:
                continue
            l = m - kk                           # dt-power
            # G = sum_k F_k * w_k, with w_k the coefficient of dt^l ds^(m-l) in the frame change
            weights = {}
            if j != 0:
                # da = ds, db = j (dt - i ds):  da^(m-k) db^k = ds^(m-k) j^k sum_l C(k,l) dt^l (-i ds)^(k-l)
                for k in range(l, m + 1):
                    w = (j ** k) * comb(k, l) * ((-i) ** (k - l))
                    if w:
                        weights[k] = w
            else:
                # da = i dt, db = ds: da^(m-k) db^k = i^(m-k) dt^(m-k) ds^k: only k = m - l
                weights[m - l] = i ** l
            acc = {}                              # (x, y) in t^x s^y with x < r  ->  row dict
            for k, w in weights.items():
                for pq in monos:
                    for (x, y), cf in mono_in_ts(c, *pq).items():
                        if x < r:
                            row = acc.setdefault((x, y), {})
                            n = idx[(k, pq)]
                            row[n] = row.get(n, 0) + w * cf
            for row in acc.values():
                row = {n: v for n, v in row.items() if v}
                if row:
                    rows.append(row)
    # (L_00): line at infinity
    for k in range(m + 1):
        rho = -((-(len(T) - eps[(0, 0)] - m + k)) // 2) - k + 2 * m + Dg - degP
        if rho <= 0:
            continue
        acc = {}
        for jj in range(k, m + 1):
            w = comb(jj, k)
            for (p, q) in monos:
                x = Dg - p - q                   # u-exponent of Ftilde
                y = q + jj - k                   # v-exponent
                if x < rho:
                    row = acc.setdefault((x, y), {})
                    n = idx[(jj, (p, q))]
                    row[n] = row.get(n, 0) + w
        for row in acc.values():
            row = {n: v for n, v in row.items() if v}
            if row:
                rows.append(row)
    return len(idx), rows, idx


def rank_modp(n, rows, p):
    piv = {}                                       # pivot column -> dense row (normalised, pivot = 1)
    for r in rows:
        v = [0] * n
        for k, x in r.items():
            v[k] = x % p
        for col in sorted(piv):
            x = v[col]
            if x:
                pr = piv[col]
                v = [(a - x * b) % p for a, b in zip(v, pr)]
        lead = next((k for k in range(n) if v[k]), None)
        if lead is None:
            continue
        inv = pow(v[lead], p - 2, p)
        v = [(a * inv) % p for a in v]
        # keep reduced echelon form: clear this column in older pivot rows
        for col, pr in piv.items():
            x = pr[lead]
            if x:
                piv[col] = [(a - x * b) % p for a, b in zip(pr, v)]
        piv[lead] = v
    return len(piv)


def rank_exact(n, rows):
    piv = {}
    for r in rows:
        v = [Fraction(0)] * n
        for k, x in r.items():
            v[k] = Fraction(x)
        for col in sorted(piv):
            x = v[col]
            if x:
                pr = piv[col]
                v = [a - x * b for a, b in zip(v, pr)]
        lead = next((k for k in range(n) if v[k]), None)
        if lead is None:
            continue
        inv = 1 / v[lead]
        v = [a * inv for a in v]
        for col, pr in piv.items():
            x = pr[lead]
            if x:
                piv[col] = [a - x * b for a, b in zip(pr, v)]
        piv[lead] = v
    return len(piv)


def job(args):
    m, T, p, exact = args
    res = conditions(m, T)
    if res[0] == 0:
        return (tuple(sorted(T)), 0, 0, 0)
    n, rows, _ = res
    rk = rank_exact(n, rows) if exact else rank_modp(n, rows, p)
    return (tuple(sorted(T)), n, len(rows), n - rk)


def label(T):
    return "{" + ",".join("(%d,%d)" % c for c in sorted(T)) + "}"


# ---------- positive controls: omega_3, omega_4 of MOONSHOT_M3.md sec. 10.4 (formulas read as data) ----------
def poly_from_terms(terms):
    out = {}
    for k, v in terms:
        out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v}


def sym_tensor_product(T1, T2):
    """symmetric differentials as dicts {(k, (p,q)): coeff} = coeff a^p b^q da^(m-k) db^k; product."""
    out = {}
    for (k1, m1), x in T1.items():
        for (k2, m2), y in T2.items():
            key = (k1 + k2, (m1[0] + m2[0], m1[1] + m2[1]))
            out[key] = out.get(key, 0) + x * y
    return {k: v for k, v in out.items() if v}


def check_in_kernel(m, T, F):
    """F: dict {(k, (p, q)): integer} giving F_k = sum coeff a^p b^q.  Exact check that every condition row
    vanishes on F."""
    n, rows, idx = conditions(m, T)
    vec = [0] * n
    for key, v in F.items():
        if key not in idx:
            return False, "monomial %r beyond the degree bound" % (key,)
        vec[idx[key]] = v
    bad = sum(1 for r in rows if sum(x * vec[k] for k, x in r.items()) != 0)
    return bad == 0, "%d of %d condition rows fail" % (bad, len(rows))


def controls():
    # 1-forms: da = (k=0), db = (k=1);  u0 = a db - b da
    da = {(0, (0, 0)): 1}
    db = {(1, (0, 0)): 1}
    def scal(poly, form):
        out = {}
        for (k, mo), x in form.items():
            for (p, q), y in poly.items():
                key = (k, (mo[0] + p, mo[1] + q))
                out[key] = out.get(key, 0) + x * y
        return {k: v for k, v in out.items() if v}
    def add(*fs):
        out = {}
        for f in fs:
            for k, v in f.items():
                out[k] = out.get(k, 0) + v
        return {k: v for k, v in out.items() if v}
    def power(f, n):
        r = {(0, (0, 0)): 1}
        for _ in range(n):
            r = sym_tensor_product(r, f)
        return r
    A = {(1, 0): 1}; Bp = {(0, 1): 1}
    u0 = add(scal({(1, 0): 1}, db), scal({(0, 1): -1}, da))
    # omega_4 numerator  Q4 = u0^4 - a^2 db^4 - b^2 da^4 - 3(a^2+b^2) da^2 db^2 + 4ab da db (da^2+db^2) + 3 da^2 db^2
    Q4 = add(power(u0, 4),
             scal({(2, 0): -1}, power(db, 4)),
             scal({(0, 2): -1}, power(da, 4)),
             scal({(2, 0): -3, (0, 2): -3}, sym_tensor_product(power(da, 2), power(db, 2))),
             scal({(1, 1): 4}, add(sym_tensor_product(power(da, 3), db), sym_tensor_product(da, power(db, 3)))),
             scal({(0, 0): 3}, sym_tensor_product(power(da, 2), power(db, 2))))
    # D = prod of the eight affine cells = (1-a^2)(1-b^2)(1-(a-b)^2)(1-(a+b)^2)
    one_m_a2 = {(0, 0): 1, (2, 0): -1}
    one_m_b2 = {(0, 0): 1, (0, 2): -1}
    one_m_amb2 = {(0, 0): 1, (2, 0): -1, (1, 1): 2, (0, 2): -1}
    one_m_apb2 = {(0, 0): 1, (2, 0): -1, (1, 1): -2, (0, 2): -1}
    D = pmul(pmul(one_m_a2, one_m_b2), pmul(one_m_amb2, one_m_apb2))
    # check D = prod_{c != 00} L_c
    Dc = {(0, 0): 1}
    for (i, j) in AFF:
        Dc = pmul(Dc, {(0, 0): 1, (1, 0): i, (0, 1): j})
    assert Dc == D
    # m = 4, T empty: e_c = 2, P = D^2, theta = Q4/D = Q4*D/P
    F4 = scal(D, Q4)
    ok4, msg4 = check_in_kernel(4, frozenset(), F4)
    # m = 3, T = {(1,0),(-1,0),(0,1),(0,-1)}: theta = N3/D, P = (1-a^2)^2 (1-b^2)^2 (1-(a-b)^2)(1-(a+b)^2)
    N3 = add(power(u0, 3), scal({(1, 0): -1}, power(db, 3)), scal({(0, 1): 1}, power(da, 3)))
    T3 = frozenset([(1, 0), (-1, 0), (0, 1), (0, -1)])
    F3 = scal(pmul(one_m_a2, one_m_b2), N3)
    ok3, msg3 = check_in_kernel(3, T3, F3)
    # negative controls: omega_4 + da^4/P (should fail); a*omega_3; theta_3 in a character with two cells fewer
    F4bad = add(F4, {(0, (0, 0)): 1})
    okb, msgb = check_in_kernel(4, frozenset(), F4bad)
    # a * omega_3 (theta multiplied by the coordinate a): must fail (pole along the line at infinity)
    ok3b, msg3b = check_in_kernel(3, T3, scal({(1, 0): 1}, F3))
    # omega_3 with its square root factor dropped, i.e. theta_3 tested in the character T3 minus two cells
    # (T = {(1,0),(-1,0)}): must fail
    T3b = frozenset([(1, 0), (-1, 0)])
    eps, e, degP, Dg = setup(3, T3b)
    # P for T3b is (1-a^2)^2 (1-b^2)(1-(a-b)^2)(1-(a+b)^2) = (1-a^2) D, so theta_3 = N3 (1-a^2) / P
    ok3c, msg3c = check_in_kernel(3, T3b, scal(one_m_a2, N3))
    print("positive control omega_4 (m=4, T={}):", ok4, "-", msg4)
    print("positive control omega_3 (m=3, T=%s):" % label(T3), ok3, "-", msg3)
    print("negative control omega_4 + da^4 (m=4, T={}): in kernel =", okb, "-", msgb)
    print("negative control a*omega_3 (m=3, T=%s): in kernel =" % label(T3), ok3b, "-", msg3b)
    print("negative control theta_3 in the character %s: in kernel =" % label(T3b), ok3c, "-", msg3c)
    return ok4 and ok3 and (not okb) and (not ok3b) and (not ok3c)


def is_prime(n):
    """deterministic Miller-Rabin for n < 3.3 * 10^24 (bases: the first 13 primes)."""
    if n < 2:
        return False
    small = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]
    for q in small:
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "controls":
        print("Written by an AI model (Claude, w3), not read by a person. orbi_affine.py controls (exact over Q)")
        ok = controls()
        print("CONTROLS", "PASS" if ok else "FAIL")
        return
    m = int(sys.argv[1])
    p = 1000000007
    exact = "--exact" in sys.argv
    for a in sys.argv[2:]:
        if a.isdigit():
            p = int(a)
    assert exact or is_prime(p), "the modulus must be a prime"
    Ts = even_sets()
    tasks = [(m, T, p, exact) for T in Ts]
    with Pool(4) as pool:
        res = pool.map(job, tasks, chunksize=1)
    print("Written by an AI model (Claude, w3), not read by a person. orbi_affine.py m=%d, %s" %
          (m, "exact over Q" if exact else "rank modulo p = %d (upper bounds)" % p))
    print("all %d even sets T of the nine cells (cells (i,j), i,j in {-1,0,1})" % len(Ts))
    nonzero = []
    total = 0
    for (T, n, nr, h) in sorted(res, key=lambda x: (len(x[0]), x[0])):
        total += h
        if h:
            nonzero.append((T, h))
        print("  T=%-50s |T|=%d unknowns=%4d rows=%5d h<=%d" % (label(T), len(T), n, nr, h))
    print("characters with h > 0: %d" % len(nonzero))
    for T, h in nonzero:
        print("   ", label(T), h)
    print("sum over all characters: %d" % total)


if __name__ == "__main__":
    main()
