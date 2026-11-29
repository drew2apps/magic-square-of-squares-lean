# Written by an AI model, not read by a person.
"""Shared helpers for the review scripts in this folder (no Gaussian factorisation anywhere in this file).
Reads brute_lines.txt (output of brute_lines.c: for each case (M, q, l) all u > v > 0 with u^2 + v^2 = (M q^l)^2) and
builds, by plain integer arithmetic on the deviations x = 2uv, the weighted relations
        den * (x_a + s * x_b) = num * x_c      (s = +1 or -1, a, b, c three distinct lines, c the weighted line)."""
import math
from collections import defaultdict

QS = (5, 13, 17, 29, 37, 41)

def load_cases(path):
    cases = {}
    for line in open(path):
        t = list(map(int, line.split()))
        M, q, l, n = t[:4]
        cases[(M, q, l)] = [(t[4 + 2*i], t[5 + 2*i]) for i in range(n)]
    return cases

def val(x, q):
    v = 0
    while x % q == 0: x //= q; v += 1
    return v

def trial_factor(M):
    f = {}; p = 2
    while p*p <= M:
        while M % p == 0: f[p] = f.get(p, 0) + 1; M //= p
        p += 1
    if M > 1: f[M] = f.get(M, 0) + 1
    return f

def lines_direct(e):
    """all (u, v), u > v > 0, u^2 + v^2 = e^2, by a direct loop over v (pure Python, for small e)."""
    out = []; e2 = e*e
    v = 1
    while 2*v*v < e2:
        u2 = e2 - v*v; u = math.isqrt(u2)
        if u*u == u2 and u > v: out.append((u, v))
        v += 1
    return sorted(out, reverse=True)

def is_identity(la, lb, lc, s, num, den):
    """the weighted relation den*(xa + s*xb) = num*xc (already known to hold for the imaginary parts 2uv) is an
    identity between the Gaussian squares (u + iv)^2 for some choice of conjugates/signs, i.e. the real parts
    u^2 - v^2 also cancel for some signs."""
    ra, rb, rc = (u*u - v*v for (u, v) in (la, lb, lc))
    for sb in (1, -1):
        for sc in (1, -1):
            if den*(ra + sb*rb) + sc*num*rc == 0: return True
    return False

def weighted_relations(cases, lam_filter=None, bound=50):
    """dict (M, (num, den)) -> list of records (q, l, ia, ib, ic, s) over all cases with l >= 1, all unordered
    pairs {a, b}, all c not in {a, b}, s = +1 (sum) or -1 (difference), with (num, den) reduced, both < bound.
    If lam_filter is a set, only those weights are kept."""
    out = defaultdict(list)
    for (M, q, l), L in cases.items():
        if l == 0: continue
        xs = [2*u*v for (u, v) in L]
        n = len(xs)
        for a in range(n):
            for b in range(a+1, n):
                for s, t in ((1, xs[a] + xs[b]), (-1, abs(xs[a] - xs[b]))):
                    for c in range(n):
                        if c == a or c == b: continue
                        g = math.gcd(t, xs[c]); nu = t//g; de = xs[c]//g
                        if nu >= bound or de >= bound: continue
                        if lam_filter is not None and (nu, de) not in lam_filter: continue
                        out[(M, (nu, de))].append((q, l, a, b, c, s))
    return out

def is_line(e, x):
    a = e*e + x; b = e*e - x
    return x > 0 and b > 0 and math.isqrt(a)**2 == a and math.isqrt(b)**2 == b

TOT_KEYS = ('calls', 'expected', 'found_in_window', 'missing', 'extra', 'identities', 'identity_returned',
            'excluded_shape', 'excluded_q', 'beyond', 'beyond_bad', 'stepA', 'stepB0', 'stepBpos', 'calls_nonempty',
            'zero_calls', 'sum_type', 'diff_type')

def compare_solve_M(hgm, cases, M, lam, records, tot, beyond_list):
    """One call of hgm.solve_M(M, coef3=lam) against the brute-force set E(M, lam) (see check_brute_vs_solveM.py).
    records = list of (q, l, ia, ib, ic, s) for this (M, lam).  Updates tot; prints MISSING / EXTRA lines."""
    nu, de = lam
    E = {}; ident = set(); allrel = set()
    for (q, l, a, b, c, s) in records:
        L = cases[(M, q, l)]; xa, xb, xc = (2*L[i][0]*L[i][1] for i in (a, b, c))
        key = (q, l, frozenset((xa, xb)), xc); allrel.add(key)
        if (nu*de) % q == 0: tot['excluded_q'] += 1; continue
        if xa % q == 0 or xb % q == 0: tot['excluded_shape'] += 1; continue
        if is_identity(L[a], L[b], L[c], s, nu, de): ident.add(key); continue
        E[key] = (s, val(xc, q))
    tot['identities'] += len(ident)
    sols, st = hgm.solve_M(M, coef3=lam); tot['calls'] += 1; tot['zero_calls'] += (st['zero'] > 0)
    S = set(); seen_beyond = set()
    for sol in sols:
        q, l, sg = sol['q'], sol['l'], sol['sigma']
        x = [q**(2*(l - n)) * abs(hgm.gmul(W, hgm.gpow(sg, 4*n))[1]) for (W, n) in sol['lines']]
        key = (q, l, frozenset(x[:2]), x[2])
        if q in QS and l <= 3 and (nu*de) % q != 0:
            S.add(key)
        elif key not in seen_beyond:
            seen_beyond.add(key)
            e = M * q**l
            good = len(set(x)) == 3 and all(is_line(e, xx) for xx in x) and \
                (de*(x[0] + x[1]) == nu*x[2] or de*abs(x[0] - x[1]) == nu*x[2])
            if q in QS and l <= 3: good = good and key in allrel
            beyond_list.append(((M, lam), key)); tot['beyond'] += 1; tot['beyond_bad'] += (not good)
    tot['expected'] += len(E); tot['found_in_window'] += len(S); tot['calls_nonempty'] += (len(E) > 0)
    miss = set(E) - S; extra = S - set(E)
    tot['identity_returned'] += len(extra & ident); extra -= ident
    tot['missing'] += len(miss); tot['extra'] += len(extra)
    for key in sorted(miss, key=str): print("MISSING (brute force has it, solve_M does not):", M, lam, key)
    for key in sorted(extra, key=str): print("EXTRA (solve_M has it, brute force does not):", M, lam, key)
    for key, (s, vc) in E.items():
        tot['sum_type' if s == 1 else 'diff_type'] += 1
        if vc == 0: tot['stepA'] += 1
        elif vc >= 2*key[1]: tot['stepB0'] += 1
        else: tot['stepBpos'] += 1

def print_tot(tot, beyond_list):
    print("  calls of solve_M:", tot['calls'], "; with a non-empty expected set:", tot['calls_nonempty'])
    print("  expected weighted configurations (distinct (M, weight, q, l, lines)):", tot['expected'],
          "= sum type", tot['sum_type'], "+ difference type", tot['diff_type'])
    print("     by shape: all three n = l (Step A):", tot['stepA'], "; third line n = 0 (Step B, l = h):", tot['stepB0'],
          "; third line 0 < n < l (Step B):", tot['stepBpos'])
    print("  returned by solve_M inside the window:", tot['found_in_window'], "; missing:", tot['missing'], "; extra:", tot['extra'])
    print("  brute-force relations NOT expected from solve_M: unweighted lines not both prime to q:", tot['excluded_shape'],
          "; q divides num*den:", tot['excluded_q'], "; identities of Gaussian squares:", tot['identities'],
          "(returned by solve_M:", tot['identity_returned'], "; calls with st['zero'] > 0:", tot['zero_calls'], ")")
    print("  solve_M solutions outside the window (other q, l > 3, or q | num*den):", tot['beyond'],
          "; failing the direct check:", tot['beyond_bad'])
    by = {}
    for (M, lam), (q, l, ab, xc) in beyond_list:
        k = ("q in list" if q in QS else "q not in list", "l<=3" if l <= 3 else "l>3"); by[k] = by.get(k, 0) + 1
    for k in sorted(by): print("     ", k, by[k])
    return not (tot['missing'] or tot['extra'] or tot['beyond_bad'] or tot['identity_returned'] or tot['expected'] == 0)
