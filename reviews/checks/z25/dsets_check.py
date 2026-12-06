# Written by an AI model (z25). Build the sets D_j from the *Lean conclusions* of GaussValuation.lean
# (alpha0_mem_D0, alpha8_mem_D8, gammaL_mem_DL, gammaU_mem_DU; gamma4_D prime by prime, assembled by hand),
# as sets of classes of K* / K*^2 (K = Q(i)), and compare with the sets used by indep_class.py (support_set)
# and gauss_descent.py (dsets). Also evaluate the five forms at the degenerate points and check that their
# classes lie in the Lean sets (non-vacuity on the actual objects). Exact integer arithmetic only.
import sys, importlib.util
from math import isqrt, gcd
from sympy import factorint

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod

def gmul(x, y): return (x[0]*y[0] - x[1]*y[1], x[0]*y[1] + x[1]*y[0])
def gconj(x): return (x[0], -x[1])
def gnorm(x): return x[0]*x[0] + x[1]*x[1]

def is_gsquare(z):
    # z in Z[i] is a square iff z = w^2; w = a + bi: a^2 - b^2 = Re, 2ab = Im, a^2 + b^2 = sqrt(N)
    N = gnorm(z); s = isqrt(N)
    if s * s != N: return False
    if (s + z[0]) % 2: return False
    A2, B2 = (s + z[0]) // 2, (s - z[0]) // 2
    a, b = isqrt(A2), isqrt(B2)
    if a*a != A2 or b*b != B2: return False
    return any(2*x*y == z[1] for x in (a, -a) for y in (b, -b))

def same_class(x, y):  # x/y in K*^2  <=>  x*y a square in Z[i] (Z[i] integrally closed)
    return is_gsquare(gmul(x, y))

def class_set_eq(A, B):
    okA = all(any(same_class(a, b) for b in B) for a in A)
    okB = all(any(same_class(a, b) for a in A) for b in B)
    distinctA = all(not same_class(A[i], A[j]) for i in range(len(A)) for j in range(i))
    distinctB = all(not same_class(B[i], B[j]) for i in range(len(B)) for j in range(i))
    return okA and okB, distinctA, distinctB

def gprime_any(p):
    for a in range(1, isqrt(p) + 1):
        b2 = p - a*a; b = isqrt(b2)
        if b*b == b2: return (a, b)
    raise ValueError

UNITS = [(1, 0), (0, 1)]          # i^a, a in {0,1}: the unit classes mod squares (isSquare_iff_of_isUnit)
def rational_classes(x):
    # Lean: delta ~ d, d squarefree, odd, d | x  (sign of d and unit w in {±1, ±i}: class i^a |d|)
    ps = [q for q in factorint(abs(x)) if q != 2]
    out = []
    for mask in range(1 << len(ps)):
        d = 1
        for k, q in enumerate(ps):
            if mask >> k & 1: d *= q
        for u in UNITS: out.append(gmul(u, (d, 0)))
    return out

def lean_sets(m, n):
    S = m*m + n*n; C = 2*S
    D0 = rational_classes(m*n)
    DL = [gmul((1, 1), x) for x in rational_classes(m*m - n*n)]
    # gamma4_D: no inert prime; 1+i | delta iff v_2(C) odd; split p: exactly one of pi, pibar iff v_p(C) odd, else none
    fC = factorint(C)
    base = [(1, 1)] if fC.get(2, 0) % 2 == 1 else [(1, 0)]
    for p, e in sorted(fC.items()):
        if p == 2 or e % 2 == 0: continue
        assert p % 4 == 1, (m, n, p)   # inert q has even exponent in C (inert_even)
        g = gprime_any(p)
        base = [gmul(x, y) for x in base for y in (g, gconj(g))]
    D4 = [gmul(u, x) for u in UNITS for x in base]
    return [D0, list(D0), D4, DL, list(DL)]

def forms(m, n, u, v):
    return [(m*v, n*u), (n*v, m*u), (u, v), (m*u - n*v, n*u - m*v), (m*u + n*v, n*u + m*v)]

def main():
    ic = load('ic_copy', sys.argv[1]); gd = load('gd_copy', sys.argv[2])
    ratios = [(195,28), (223,167), (440,279), (609,200), (627,364), (719,161), (809,409), (861,620), (991,263),
              (820,799), (889,320), (4,3), (7,1), (12,5), (24,7), (17,7), (31,17), (945,248), (631,71)]
    allok = True
    for (m, n) in ratios:
        assert gcd(m, n) == 1
        L = lean_sets(m, n)
        I = ic.global_sets(m, n)
        G = gd.dsets(m, n)
        res = []
        for j in range(5):
            e1, dl, di = class_set_eq(L[j], I[j]); e2, _, dg = class_set_eq(L[j], G[j])
            ok = e1 and e2 and dl and di and dg
            allok &= ok
            res.append('%d%s' % (len(L[j]), '' if ok else '!'))
        # degenerate points: S square -> (u,v) = (1,1), (1,-1) (t = ±1); S twice a square -> (0,1), (1,0)
        S = m*m + n*n; r = isqrt(S); r2 = isqrt(S // 2)
        pts = [(1, 1), (-1, 1)] if r*r == S else ([(0, 1), (1, 0)] if S % 2 == 0 and 2*r2*r2 == S else [])
        dg_ok = []
        for (u, v) in pts:
            vals = forms(m, n, u, v)
            conds = [gnorm(vals[0]), gnorm(vals[1]), 2*S*gnorm(vals[2]), 2*gnorm(vals[3]), 2*gnorm(vals[4])]
            sq = all(isqrt(c)**2 == c for c in conds)
            inL = all(any(same_class(vals[j], x) for x in L[j]) for j in range(5))
            dg_ok.append('t=%s/%s:%s%s' % (u, v, 'conds' if sq else 'NOTSQ', '+inD' if inL else '-NOTIN'))
        print('(%d,%d) S=%d |D_j| (Lean) = %s ; equal to indep_class and gauss_descent: %s ; degenerate: %s'
              % (m, n, S, '/'.join(res), all('!' not in x for x in res), ' '.join(dg_ok) or 'none'))
    print('ALL EQUAL:', allok)

main()
