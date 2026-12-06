# Written by an AI model (z51), not read by a person.
"""Review z51, task 2: an own local test of the laws L1, L2k, L2a, L3 of XF-8 (EXCEPTIONAL_FAMILY.md section 11),
independent of the repository's local test (tuple_descent.Local).

For a square-type ratio m:n (m > n, m^2 + n^2 = k^2) and a prime p, random primitive integer pairs (u, v) (with a share
forced to p | u or p | v, so that p | d0 or p | d8 occurs) are kept when the local conditions hold at p:
F0 = m^2 v^2 + n^2 u^2, F8 = n^2 v^2 + m^2 u^2 and F4/k^2 = 2(u^2 + v^2) are squares in Q_p (the forms L, U are not
imposed: a larger set of local points, so a stronger test).  Classes: for p = 1 mod 4, iota in Z_p with iota^2 = -1,
gamma^+ = image under i -> iota of gamma0 = m v + i n u, gamma8 = n v - i m u, gamma4' = (1 + i)(u + i v); the class
of d_j in Q_p*/Q_p*^2 is that of gamma_j^+ (equal to that of gamma_j^- because the norm is a square), recorded as
(parity of the valuation, Legendre symbol of the unit part).  For p = 3 mod 4 (L1 only) the parity of the Gaussian
valuation min(v_p(Re), v_p(Im)).  Laws (as stated in section 11):
  L1  (p | mn odd):                 not both v_p(d0), v_p(d8) odd
  L2k (p | k):                      d0, d8 units at p and chi(d0 d8) = chi(2)
  L2a (p | m^2 - n^2, p = 1 mod 8): d0 d8 a unit square at p
  L3  (p | mn, p = 1 mod 8):        p | d0 => d8, d4 units and chi(d8 d4) = eps_p chi(c); p | d8 => chi(d0 d4) = eps_p chi(c)
                                    eps_p = chi(1 + iota), c = n if p | m, m if p | n
Controls (that the laws are not forced by the sampling): the single classes take both Legendre values; at p | k,
chi(d0 d8) = -1 occurs (p = 5 mod 8); in L3, chi(d8 d4) = -1 occurs (eps_p = -1), so "= +1" would be a wrong law.
usage: python3 -I l_laws.py MMAX SAMPLES"""
import sys, random, time
from math import gcd, isqrt
from sympy import factorint
from sympy.ntheory.residue_ntheory import sqrt_mod

E = 10
def leg(a, p): return 1 if pow(a % p, (p - 1) // 2, p) == 1 else -1
def val(x, p):
    if x == 0: return None
    v = 0
    while x % p == 0: x //= p; v += 1
    return v
def cls(x, p, prec):
    """class of x mod p^prec in Q_p*/squares: (v mod 2, chi(unit)), or None if x = 0 mod p^(prec - 2)."""
    x %= p**prec
    v = val(x, p)
    if v is None or v > prec - 3: return None
    return (v % 2, leg(x // p**v, p))
def is_sq(F, p):
    v = val(F, p)
    if v is None: return False
    return v % 2 == 0 and leg(F // p**v, p) == 1
def iota(p, prec):
    i = sqrt_mod(p - 1, p)
    P = p**prec
    for _ in range(prec + 2): i = (i - (i*i + 1) * pow(2*i, -1, P)) % P
    assert (i*i + 1) % P == 0
    return i

MMAX = int(sys.argv[1]); NS = int(sys.argv[2]); rng = random.Random(20261129)
t0 = time.time()
st = {}
def bump(k, n=1): st[k] = st.get(k, 0) + n
ratios = []
for r in range(2, isqrt(MMAX) + 2):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        m0, n0 = r*r - s*s, 2*r*s; M, N = max(m0, n0), min(m0, n0)
        if M <= MMAX: ratios.append((M, N, r*r + s*s))
for (m, n, k) in ratios:
    fmn = factorint(m*n); fab = factorint(m*m - n*n); fk = factorint(k)
    tasks = []
    for p in fmn:
        if p == 2: continue
        tasks.append((p, 'mn'))
    for p in fab:
        if p % 8 == 1: tasks.append((p, 'ab'))
    for p in fk: tasks.append((p, 'k'))
    for (p, kind) in tasks:
        prec = E; P = p**prec
        io = iota(p, prec + 2) if p % 4 == 1 else None
        epsp = leg(1 + io, p) if io is not None else None
        c = n if m % p == 0 else m
        for it in range(NS):
            u = rng.randrange(P); v = rng.randrange(P)
            if it % 3 == 1: u = (u * p**rng.randrange(1, 4)) % P
            if it % 3 == 2: v = (v * p**rng.randrange(1, 4)) % P
            if u % p == 0 and v % p == 0: continue
            if not (is_sq(m*m*v*v + n*n*u*u, p) and is_sq(n*n*v*v + m*m*u*u, p) and is_sq(2*(u*u + v*v), p)): continue
            if p % 4 == 3:                                       # L1 at an inert prime
                vv = lambda x: 99 if x == 0 else val(x, p)
                g0 = min(vv(m*v), vv(n*u)); g8 = min(vv(n*v), vv(m*u))
                if g0 >= prec - 2 or g8 >= prec - 2: continue
                bump(('L1', 'inert', 'tested')); bump(('L1', 'inert', 'nonvacuous'), (g0 % 2) + (g8 % 2) >= 1)
                if g0 % 2 and g8 % 2: bump(('L1', 'inert', 'VIOLATION'))
                continue
            Pp = p**(prec + 2)
            c0 = cls(m*v + io*n*u, p, prec + 2); c8 = cls(n*v - io*m*u, p, prec + 2); c4 = cls((1 + io)*(u + io*v), p, prec + 2)
            c0m = cls(m*v - io*n*u, p, prec + 2); c8m = cls(n*v + io*m*u, p, prec + 2)
            if None in (c0, c8, c4, c0m, c8m): bump(('undecided', kind)); continue
            assert c0 == c0m and c8 == c8m, (m, n, p, u, v)          # the class of d_j is rational: both embeddings agree
            bump(('both embeddings agree',))
            if kind == 'mn':
                bump(('L1', 'split', 'tested')); bump(('L1', 'split', 'nonvacuous'), c0[0] + c8[0] >= 1)
                if c0[0] and c8[0]: bump(('L1', 'split', 'VIOLATION'))
                if p % 8 == 1 and (c0[0] or c8[0]):
                    other = c8 if c0[0] else c0
                    want = epsp * leg(c, p)
                    bump(('L3', 'tested'))
                    if other[0] or c4[0] or other[1] * c4[1] != want: bump(('L3', 'VIOLATION'))
                    if not (other[0] or c4[0]) and other[1] * c4[1] == -1: bump(('L3', 'control: chi(d8 d4) = -1 occurs (eps_p = -1)'))
                    if not other[0] and other[1] == -1: bump(('L3', 'control: chi of the other class = -1 occurs'))
                    if c4[0] or c4[1] != 1: bump(('L3', 'local class of gamma4 not a square (allowed: d4 in {1, 2} is a global fact)'))
                    if leg(c, p) != 1: bump(('L3', 'chi(c) = -1'))
            elif kind == 'k':
                bump(('L2k', 'tested'))
                if c0[0] or c8[0] or c0[1] * c8[1] != leg(2, p): bump(('L2k', 'VIOLATION'))
                if not (c0[0] or c8[0]) and c0[1] * c8[1] == -1: bump(('L2k', 'control: chi(d0 d8) = -1 occurs (p = 5 mod 8)'))
                if not c0[0] and c0[1] == -1: bump(('L2k', 'control: chi(d0) = -1 occurs'))
            elif kind == 'ab':
                bump(('L2a', 'tested'))
                if c0[0] or c8[0] or c0[1] * c8[1] != 1: bump(('L2a', 'VIOLATION'))
                if not c0[0] and c0[1] == -1: bump(('L2a', 'control: chi(d0) = -1 occurs'))
print("Written by an AI model (z51), not read by a person.")
print('square-type ratios with m <=', MMAX, ':', len(ratios), '; samples per (ratio, prime):', NS, '; precision p^%d' % E)
for k_ in sorted(st, key=str): print(k_, st[k_])
print('run time %.0f s' % (time.time() - t0))
viol = sum(v for k_, v in st.items() if 'VIOLATION' in k_)
ctrl = all(any(k_[0] == L and 'control' in k_[1] for k_ in st) for L in ('L2k', 'L2a', 'L3'))
print('# matches' if viol == 0 and ctrl else '# DIFFERS'); sys.exit(0 if viol == 0 and ctrl else 1)
