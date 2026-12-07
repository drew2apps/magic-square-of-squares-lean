# Written with Claude (an AI model), 6 December 2026 (UTC), as an independent check (release 0.9.1).
# Own verifier of an Atkin-Morain ECPP certificate (PARI's primecert format [N, t, s, a4, P]); no PARI used.
# Criterion (Goldwasser-Kilian / Atkin-Morain): gcd(N,6)=1, gcd(4a^3+27b^2, N)=1, P on y^2=x^3+a x+b mod N,
# m = N+1-t = s*q, q > (N^(1/4)+1)^2, Q = [s]P computed with every inversion valid mod N (so Q is affine mod every
# prime p | N), and [q-1]Q computed the same way equals -Q (so [q]Q = O mod every p). Then any prime p | N has a point
# of order q, so q <= (sqrt(p)+1)^2, forcing p > sqrt(N): N is prime provided q is. The last q is checked by a
# deterministic Miller-Rabin set (valid below 3.3*10^24) or by trial division.
# Usage: python3 -I -B verify_ecpp.py <cert.json>
import sys, json, math
d = json.load(open(sys.argv[1]))
class Fail(Exception): pass
def inv(x, N):
    g = math.gcd(x % N, N)
    if g != 1: raise Fail('non-invertible denominator; gcd %d' % g)
    return pow(x, -1, N)
def add(P, Q, a, N):
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P; x2, y2 = Q
    if (x1 - x2) % N == 0:
        if (y1 + y2) % N == 0: return None
        if (y1 - y2) % N != 0: raise Fail('inconsistent points')
        lam = (3 * x1 * x1 + a) * inv(2 * y1, N) % N
    else:
        lam = (y2 - y1) * inv(x2 - x1, N) % N
    x3 = (lam * lam - x1 - x2) % N
    return (x3, (lam * (x1 - x3) - y1) % N)
def mul(k, P, a, N, forbid_O=True):
    # left-to-right double and add; every intermediate must be affine (k < order) when forbid_O
    R = None
    for bit in bin(k)[2:]:
        R = add(R, R, a, N)
        if bit == '1': R = add(R, P, a, N)
        if R is None and forbid_O: raise Fail('hit O early')
    return R
def mr_det(n):
    if n < 2: return False
    small = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]
    for p in small:
        if n % p == 0: return n == p
    assert n < 3317044064679887385961981
    dd, r = n - 1, 0
    while dd % 2 == 0: dd //= 2; r += 1
    for a in small:
        x = pow(a, dd, n)
        if x in (1, n - 1): continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
def iroot4_ceil_bound(N):
    # returns integer bound B with (N^(1/4)+1)^2 <= B, using integer arithmetic: (N^(1/4)+1)^2 = sqrt(N) + 2 N^(1/4) + 1
    r2 = math.isqrt(N) + 1; r4 = math.isqrt(math.isqrt(N)) + 2
    return r2 + 2 * r4 + 1
steps = d['steps']; prevq = None
assert int(steps[0]['N']) == int(d['q'])
for i, st in enumerate(steps):
    N, t, s, a = int(st['N']), int(st['t']), int(st['s']), int(st['a4'])
    x, y = int(st['P'][0]) % N, int(st['P'][1]) % N
    if prevq is not None: assert N == prevq, 'chain broken at step %d' % i
    assert math.gcd(N, 6) == 1
    b = (y * y - x ** 3 - a * x) % N
    assert math.gcd((4 * a ** 3 + 27 * b * b) % N, N) == 1
    m = N + 1 - t
    assert m > 0 and m % s == 0
    q = m // s
    assert q > iroot4_ceil_bound(N), 'q too small at step %d' % i
    Q = mul(s, (x, y), a, N)                   # affine, so non-zero mod every p | N
    R = mul(q - 1, Q, a, N)                    # affine
    assert R is not None and R[0] == Q[0] and (R[1] + Q[1]) % N == 0, '[q]Q != O at step %d' % i
    prevq = q
    print('step %2d: N has %3d digits, q has %3d digits: OK' % (i + 1, len(str(N)), len(str(q))))
print('last q =', prevq, 'deterministic MR prime:', mr_det(prevq))
print('CERTIFICATE VALID (own verifier):', mr_det(prevq))
