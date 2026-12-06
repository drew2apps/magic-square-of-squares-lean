"""Written by an AI model, not read by a person.

THEOREM_E_LEAN_READY.md: a decision procedure for Cand(m, n) that uses only integers (trial division, Euler's
criterion; no PARI, no Gaussian integers), and tests.

Definitions (coprime m > n > 0):
  H2(m, n):   4 | mn,  or  m, n odd and m = +-n (mod 8).
  Cand(m, n) (for H2; empty otherwise): the squarefree delta = base * prod(T), T a set of odd primes p | mn with
              p = +-1 (mod 8), base = (2 if mn is even and v_2(mn) is even, else 1) * prod of the primes p | mn with
              p = +-3 (mod 8) and v_p(mn) odd, such that
                (a) if m, n are odd: delta = +-1 (mod 8);
                (b) for every prime q = 1 (mod 4) dividing (m^2 - n^2)(m^2 + n^2): delta is a non-zero square mod q.
  partner(m, n) = (m + n, m - n), divided by 2 if m, n are odd.
  For coprime u, v with v >= 0 and F0 = f0^2, F8 = f8^2 (f0, f8 > 0):  N = mn (f0 + mv)(f8 + nv).

Tests:
  T1  the laws E-i ... E-iv and the lemmas L2, L4, L5 (which need F0, F8 only) on N at integer points (|u| <= 60, 0 <= v <= 60, m <= 60) where F0 and F8 are squares
      (E-i, E-iv, which use only F0, F8) and where L is a square as well (E-ii, E-iii); sqf(N) in Cand at the points
      with F0, F8, L, U all squares (these exist only at degenerate ratios in this box);
      and that 2 (f0 + mv)(f8 + nv)(g + w) is a square (the link with Lemma C1 of PAIRING_CONJECTURE.md).
  T2  against the repository's residual-tuple code (reviews/checks/z16/z16_five.residual, four forms, every bad
      prime): for every coprime ratio m <= 150 and for every tier-A passer m <= 2000:
        every residual tuple has sqf(mn d0 d8) in Cand(m, n) and sqf(MN dL dU) in Cand(M, N), (M, N) the partner;
        so Cand empty on a side  =>  no residual tuple;   outside H2 there is no residual tuple.
usage (from the repository root): python3 -I experiments/local_laws_and_pairings/good_prime_mechanism/theorem_e.py [t1|t2a|t2b]"""
import sys, math, itertools, collections
from pathlib import Path
HERE = Path(__file__).resolve().parent; REPO = HERE.parent.parent.parent

def fact(x):
    x = abs(int(x)); f = {}; p = 2
    while p*p <= x:
        while x % p == 0: f[p] = f.get(p, 0) + 1; x //= p
        p += 1 if p == 2 else 2
    if x > 1: f[x] = f.get(x, 0) + 1
    return f
def sqf(x): return math.prod(p for p, e in fact(x).items() if e % 2)
def vp(x, p):
    v = 0
    while x % p == 0: x //= p; v += 1
    return v
def is_qr(a, q): return pow(a % q, (q - 1)//2, q) == 1
def H2(m, n): return (m*n) % 4 == 0 or ((m*n) % 2 == 1 and ((m - n) % 8 == 0 or (m + n) % 8 == 0))
def partner(m, n):
    M, N = m + n, m - n
    return (M//2, N//2) if M % 2 == 0 else (M, N)
def cand(m, n):
    assert m > n > 0 and math.gcd(m, n) == 1
    if not H2(m, n): return []
    f = fact(m*n); odd = (m*n) % 2 == 1
    base = (2 if (not odd and f[2] % 2 == 0) else 1) * math.prod(p for p, e in f.items() if p % 8 in (3, 5) and e % 2)
    free = [p for p in f if p % 8 in (1, 7)]
    qs = [q for q in fact((m*m - n*n)*(m*m + n*n)) if q % 4 == 1]
    out = []
    for T in itertools.product((0, 1), repeat=len(free)):
        d = base * math.prod(p for p, e in zip(free, T) if e)
        if odd and d % 8 not in (1, 7): continue
        if all(is_qr(d, q) for q in qs): out.append(d)
    return sorted(out)
def degenerate(m, n):
    C = m*m + n*n
    return math.isqrt(C)**2 == C or math.isqrt(2*C)**2 == 2*C
def sq(x):
    r = math.isqrt(x)
    return r if r*r == x else None

def t1():
    c = collections.Counter(); ok = True
    for m in range(2, 61):
        for n in range(1, m):
            if math.gcd(m, n) != 1: continue
            fmn = fact(m*n); A = m*m - n*n; C = m*m + n*n; qs = [q for q in fact(A*C) if q % 4 == 1]
            for v in range(0, 61):
                for u in range(-60, 61):
                    if math.gcd(u, v) != 1: continue
                    f0 = sq(m*m*v*v + n*n*u*u); f8 = sq(n*n*v*v + m*m*u*u)
                    if f0 is None or f8 is None: continue
                    c['points with F0, F8 squares'] += 1
                    N = m*n*(f0 + m*v)*(f8 + n*v); g = m*n*(u*u + v*v); w = f0*f8
                    ok &= sq(2*(f0 + m*v)*(f8 + n*v)*(g + w)) is not None            # link with Lemma C1
                    for p in fact(N):                                               # E-i
                        if p > 2 and p not in fmn: c['E-i cases'] += 1; ok &= vp(N, p) % 2 == 0
                    for q in qs:                                                    # E-iv
                        e = vp(N, q); c['E-iv cases'] += 1; ok &= e % 2 == 0 and is_qr(N // q**e, q)
                    X0, X8 = f0 + m*v, f8 + n*v                                    # lemmas L2, L4, L5 need F0, F8 only
                    for p in fmn:
                        if p > 2 and (u*v) % p: c['L2 cases'] += 1; ok &= vp(X0, p) % 2 == 0 and vp(X8, p) % 2 == 0
                    if (m*n) % 2 == 0 and (u*v) % 2 == 1:
                        c['L4 cases'] += 1; ok &= (m*n) % 4 == 0 and (vp(X0, 2) + vp(X8, 2)) % 2 == 1
                    if (m*n) % 2 == 1:
                        e2 = vp(N, 2); c['L5 cases'] += 1; ok &= (u*v) % 4 == 0 and e2 % 2 == 0 and (N >> e2) % 8 in (1, 7)
                    L = sq((m + n)**2*(u - v)**2 + (m - n)**2*(u + v)**2)
                    if L is None: continue
                    c['points with F0, F8, L squares'] += 1
                    for p in fmn:                                                   # E-ii
                        if p % 8 in (3, 5): c['E-ii cases'] += 1; ok &= (vp(N, p) - fmn[p]) % 2 == 0
                    e2 = vp(N, 2); c['E-iii cases'] += 1                            # E-iii
                    if (m*n) % 2 == 0: ok &= (e2 - fmn[2]) % 2 == 1 and (m*n) % 4 == 0
                    else: ok &= e2 % 2 == 0 and (N >> e2) % 8 in (1, 7)
                    if sq((m - n)**2*(u - v)**2 + (m + n)**2*(u + v)**2) is None: continue
                    c['points with F0, F8, L, U squares'] += 1; c['of them at a non-degenerate ratio'] += not degenerate(m, n)
                    ok &= H2(m, n) and sqf(N) in cand(m, n)
    print('T1 (m <= 60, |u| <= 60, 0 <= v <= 60): %s' % dict(c))
    return ok and c['of them at a non-degenerate ratio'] == 0

def load_classes():
    CL = collections.defaultdict(set)
    for l in open(REPO / 'scripts' / 'census' / 'g1_full' / 'modp_classes.txt'):
        p, r = map(int, l.split()); CL[p].add(r)
    return CL
def t2(which):
    sys.path.insert(0, str(REPO / 'reviews' / 'checks' / 'z16'))
    import z16_five as Z
    if which == 'a':
        pairs = [(m, n) for m in range(2, 151) for n in range(1, m) if math.gcd(m, n) == 1]; name = 'every coprime ratio m <= 150'
    else:
        CL = load_classes()
        def tierA(m, n): return any(n % p and (m*pow(n, -1, p)) % p in CL[p] for p in CL) or any(q % 8 == 5 and e % 2 for q, e in fact(m*m + n*n).items())
        pairs = [(m, n) for m in range(2, 2001) for n in range(1, m) if math.gcd(m, n) == 1 and not degenerate(m, n) and not tierA(m, n)]
        name = 'the non-degenerate ratios m <= 2000 that pass both tier-A tests'
    c = collections.Counter(); ok = True
    for m, n in pairs:
        c['ratios'] += 1; h = H2(m, n); c['with H2'] += h
        M, N = partner(m, n); c1 = cand(m, n); c2 = cand(M, N) if h else []
        ok &= H2(M, N) == h
        empty = (not c1) or (not c2)
        c['Cand empty on a side (H2 ratios)'] += h and empty
        T = Z.residual(m, n, five=False)
        c['ratios with a residual tuple'] += bool(T); c['residual tuples'] += len(T)
        if T and degenerate(m, n): c['ratios with a residual tuple that are degenerate'] += 1
        if T: ok &= h and not empty
        for d0, d8, dL, dU in T:
            a = sqf(m*n*d0*d8) in c1; b = sqf(M*N*dL*dU) in c2
            c['tuples with delta08 in Cand(m,n)'] += a; c['tuples with deltaLU in Cand(partner)'] += b; ok &= a and b
    print('T2 on %s: %s' % (name, dict(c)))
    return ok

if __name__ == '__main__':
    arg = sys.argv[1] if len(sys.argv) > 1 else 't1'
    ok = t1() if arg == 't1' else t2(arg[-1])
    print('# matches' if ok else '# DIFFERS')
