"""Written by an AI model, not read by a person.

Library of local_law_2_5 (no output of its own).  An implementation of the exact local test of a tuple of square classes
at a prime p, written without the repository's local code (scripts/census/cover_descent/tuple_descent.py and
experiments/census_extended/stress_test_and_degenerate_types/g1/exact_local.py are used only by ll_crosscheck.py, for comparison).

Convention (the repository's; LOCAL_LAW.md, section 1).  Forms over Z[i], as pairs (real, imaginary):
    g0 = m v + i n u,  g8 = n v - i m u,  gL = (m+n)(u-v) + i (m-n)(u+v),  gU = (m-n)(u-v) + i (m+n)(u+v).
A tuple (d0, d8, dL, dU) of squarefree positive integers passes at p for the ratio m:n when there is a primitive
(u, v) in Z_p^2 with d_j g_j(u, v) a square of (Q_p tensor Q(i))^* for the four j.  The centre form is not part of the
four-form test.  Only the label of the tuple at p matters:
    p = 2:        the class of d in Q_2(i)^*/squares, one of {1, 2, 3, 6} (5 ~ 3, 7 ~ 1), coded 0..3 = two + 2*three;
    p = 1 mod 4:  (v_p(d) mod 2, 0 if d/p^v is a square mod p else 1), coded v + 2*chi;
    p = 3 mod 4:  v_p(d) mod 2.
joint(...) is a search over discs of P^1(Z_p) that uses (m, n) and (u, v) only modulo p^N and p^k (k <= N) and returns
three-valued answers (the lifting lemmas LL-A2, LL-A5 of LOCAL_LAW.md say when a class is decided).  exact_allowed(...)
is the exact allowed set of an integer ratio.
"""
from itertools import product

def vp(x, p):
    if x == 0: return None
    v = 0
    while x % p == 0: x //= p; v += 1
    return v

def forms(m, n):
    """Each form as ((ar, ai), (br, bi)): g = a u + b v."""
    return [((0, n), (m, 0)), ((0, -m), (n, 0)), ((m + n, m - n), (-(m + n), m - n)), ((m - n, m + n), (-(m - n), m + n))]

def value(f, u, v):
    (ar, ai), (br, bi) = f
    return (ar*u + br*v, ai*u + bi*v)

def sqrt_m1(p, N):
    r = next(x for x in range(2, p) if (x*x + 1) % p == 0); M = p**N
    for _ in range(N.bit_length() + 2): r = (r - (r*r + 1)*pow(2*r, -1, M)) % M
    assert (r*r + 1) % M == 0
    return r                                           # the smaller root modulo p (2 for p = 5)

def chi(a, p): return 0 if pow(a % p, (p - 1)//2, p) == 1 else 1

def nlabels(p): return 4 if (p == 2 or p % 4 == 1) else 2

def dlabel(d, p):
    """Label of a positive integer d at p."""
    if p == 2:
        b = vp(d, 2); o = d >> b
        return (b % 2) + 2*(1 if o % 8 in (3, 5) else 0)
    v = vp(d, p); o = d // p**v
    return (v % 2) + 2*chi(o, p) if p % 4 == 1 else v % 2

def unit_orbit(lab, p):
    """The other tuple of labels obtained by multiplying every class by a non-square unit of Z_p (3 for p = 2)."""
    if p == 2 or p % 4 == 1: return tuple(l ^ 2 for l in lab)
    return lab

DEAD, UND = -1, -2
def status2(z, k):
    """z = x + i y known modulo 2^k.  DEAD: the class is decided and is not that of a rational number; UND: not decided;
    otherwise the label 0..3 (LL-A2: decided when 2^b || z and b + 3 <= k)."""
    M = 1 << k; x, y = z[0] % M, z[1] % M; b = 0
    while b < k and not (x >> b) & 1 and not (y >> b) & 1: b += 1
    if b >= k: return UND
    X, Y = x >> b, y >> b
    if X & 1 and Y & 1: return DEAD                    # norm = 2 (mod 4) times 4^b
    if k - b < 2: return UND
    e, o = (Y, X) if X & 1 else (X, Y)
    if e % 4 == 2: return DEAD                         # norm = 5 (mod 8) times 4^b
    if k - b < 3: return UND
    two = (b + (0 if X & 1 else 1)) % 2
    three = (1 if o % 8 in (3, 5) else 0) ^ (1 if e % 8 == 4 else 0)
    return two + 2*three

def status1(z, k, p, iota):
    """p = 1 mod 4, z known modulo p^k, iota a square root of -1 modulo p^k at least.  Returns (status, hint)."""
    M = p**k; out = []
    for s in (1, -1):
        w = (z[0] + s*iota*z[1]) % M
        out.append(None if w == 0 else (vp(w, p) % 2) + 2*chi(w // p**vp(w, p), p))
    if out[0] is None or out[1] is None:
        return UND, (out[0] if out[1] is None else out[1])
    return (out[0] if out[0] == out[1] else DEAD), None

def status3(z, k, p):
    M = p**k; x, y = z[0] % M, z[1] % M
    if x == 0 and y == 0: return UND
    v = min(t for t in (vp(x, p), vp(y, p)) if t is not None)
    a, b = x // p**v, y // p**v
    return (v % 2) if chi(a*a + b*b, p) == 0 else DEAD   # a unit of Z_p[i] is a square iff its norm is a square mod p

def joint(p, m, n, N, target=None):
    """(m, n) primitive, known modulo p^N.  Returns (sure, maybe): sure = label tuples with a witness disc on which every
    class is decided (valid for every ratio in the class of (m : n) modulo p^N); maybe = label tuples that an undecided
    disc of depth N could still carry.  A tuple outside sure | maybe is excluded for every ratio of the class.
    target: if given, a set of label tuples; discs that cannot carry any of them are dropped (pruning only)."""
    F = forms(m, n); sure = set(); maybe = set(); nl = nlabels(p)
    iota = sqrt_m1(p, N) if p % 4 == 1 else None
    stack = [(c, t0, 1) for c in (0, 1) for t0 in range(p) if c == 0 or t0 == 0]
    while stack:
        c, t0, k = stack.pop(); u, v = (t0, 1) if c == 0 else (1, t0)
        res = []; dead = False
        for f in F:
            z = value(f, u, v)
            if p == 2: st = (status2(z, k), None)
            elif p % 4 == 1: st = status1(z, k, p, iota)
            else: st = (status3(z, k, p), None)
            if st[0] == DEAD: dead = True; break
            res.append(st)
        if dead: continue
        if target is not None:
            opts = [([r[0]] if r[0] >= 0 else ([r[1]] if r[1] is not None else list(range(nl)))) for r in res]
            if not any(all(t[j] in opts[j] for j in range(4)) for t in target): continue
        if all(r[0] >= 0 for r in res):
            t = tuple(r[0] for r in res); sure.add(t); sure.add(unit_orbit(t, p)); continue
        if k < N: stack += [(c, t0 + j*p**k, k + 1) for j in range(p)]; continue
        opts = [([r[0]] if r[0] >= 0 else ([r[1]] if r[1] is not None else list(range(nl)))) for r in res]
        for t in product(*opts): maybe.add(t); maybe.add(unit_orbit(t, p))
    maybe -= sure
    if target is not None: sure &= target; maybe &= target
    return sure, maybe

def exact_allowed(p, m, n, BIG=80):
    """The exact set of label tuples allowed at p for the integer ratio m:n (m n (m^2 - n^2) != 0)."""
    if p == 2:
        sure, maybe = joint(2, m, n, 4); assert not maybe         # Theorem LL-2G: decided modulo 16
        return sure
    F = forms(m, n); out = set()
    if p % 4 == 3:
        def gv(z): return min(t for t in (vp(z[0], p), vp(z[1], p)) if t is not None)
        stack = [(c, t0, 1) for c in (0, 1) for t0 in range(p) if c == 0 or t0 == 0]
        while stack:
            c, t0, k = stack.pop(); u, v = (t0, 1) if c == 0 else (1, t0); assert k < BIG
            lab = []; dead = False; und = False
            for f in F:
                a = value(f, u, v); b = f[0] if c == 0 else f[1]                # g(t0 + p^k x) = a + b p^k x
                if a == (0, 0) or gv(a) >= gv(b) + k: und = True; continue
                w = gv(a); x, y = a[0] // p**w, a[1] // p**w
                if chi(x*x + y*y, p): dead = True; break
                lab.append(w % 2)
            if dead: continue
            if und: stack += [(c, t0 + j*p**k, k + 1) for j in range(p)]
            else: out.add(tuple(lab))
        return out
    M = p**BIG; iota = sqrt_m1(p, BIG)
    stack = [(c, t0, 1) for c in (0, 1) for t0 in range(p) if c == 0 or t0 == 0]
    while stack:
        c, t0, k = stack.pop(); u, v = (t0, 1) if c == 0 else (1, t0); assert k < BIG//2 - 2
        cls = []; nonconst = []
        for j, f in enumerate(F):
            a = value(f, u, v); b = f[0] if c == 0 else f[1]
            for s in (1, -1):
                aa = (a[0] + s*iota*a[1]) % M; bb = (b[0] + s*iota*b[1]) % M
                va = vp(aa, p); vb = vp(bb, p); assert vb is not None and vb < BIG//2
                if va is not None and va < vb + k:
                    assert va < BIG//2; cls.append((va % 2) + 2*chi(aa // p**va, p))
                else: cls.append(None); nonconst.append(2*j + (0 if s == 1 else 1))
        if len(nonconst) >= 2: stack += [(c, t0 + j*p**k, k + 1) for j in range(p)]; continue
        if len(nonconst) == 1:                                    # one component with a root in the disc: it takes every class
            i = nonconst[0]; cls[i] = cls[i ^ 1]
        if all(cls[2*j] == cls[2*j + 1] for j in range(4)):
            t = tuple(cls[2*j] for j in range(4)); out.add(t); out.add(unit_orbit(t, p))
    return out

def p1_classes(p, N):
    """Representatives (m, n) of P^1(Z/p^N)."""
    M = p**N
    return [(a, 1) for a in range(M)] + [(1, b) for b in range(0, M, p)]

TAU = {'tau+': (2, 1, 1, 7), 'tau-': (2, 1, 14, 2)}
def tuple_label(t, p): return tuple(dlabel(d, p) for d in t)
