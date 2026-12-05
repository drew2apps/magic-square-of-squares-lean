# Written by an AI model (the conductor), not read by a person.
# Independent check (no PARI) of PARITY_NOTE.md's w(E') and w(E''): models from models.gp (y^2 = cubic in X = t^2),
# put in Weierstrass form here by hand, root numbers by the repo's lball_exact.py (Tate's algorithm, Rohrlich/Rizzo).
import sys, math, random
import os  # I25
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))), 'scripts', 'second_descent'))  # I25: was the conductor's clone, /home/claude/conductor/index/repo/scripts/second_descent
import lball_exact as L
from parity_barrier_check_E08_ELU import primes, v2, leg
def pmul(f, g):
    h = [0]*(len(f)+len(g)-1)
    for i, a in enumerate(f):
        for j, b in enumerate(g): h[i+j] += a*b
    return h
def quad(A, B, C): return [C, B, A]  # A t^2 + B t + C, coefficients low to high
def model(m, n, which):
    f0, f8 = quad(n*n, 0, m*m), quad(m*m, 0, n*n)
    fL = [ (m+n)**2 + (m-n)**2, -2*(m+n)**2 + 2*(m-n)**2, (m+n)**2 + (m-n)**2 ]
    fU = [ (m-n)**2 + (m+n)**2, -2*(m-n)**2 + 2*(m+n)**2, (m-n)**2 + (m+n)**2 ]
    f4 = [2*(m*m+n*n), 0, 2*(m*m+n*n)]
    f = pmul(pmul(f0, f8), f4) if which == "E'" else pmul(pmul(fL, fU), f4)
    assert all(c == 0 for c in f[1::2]); c0, c1, c2, c3 = f[0::2]
    return (0, c2, 0, c1*c3, c0*c3*c3)          # (c3 y)^2 = (c3 X)^3 + c2 (c3 X)^2 + c1 c3 (c3 X) + c0 c3^2
def bprod(m, n, tw):
    b = m*m + n*n; s = 1
    for p in primes(b):
        v = 0; bb = b
        while bb % p == 0: bb //= p; v += 1
        if v % 2 == 0: s *= -L.legendre(tw*bb % p, p) if (tw*bb) % p else 0
    return s
def vp(x, p):
    v = 0
    while x % p == 0: x //= p; v += 1
    return v
def vp(x, p):
    v = 0
    while x % p == 0: x //= p; v += 1
    return v
def wEp(m, n):
    s = -1; a = m*m - n*n
    for p in primes(m*n):
        if p != 2: s *= -L.legendre(2, p)
    for p in primes(a):
        if vp(a, p) % 2: s *= L.legendre(-1, p)
    return s*bprod(m, n, 1)
def wEpp(m, n):
    e = v2(m*n); o = (m*n) >> e
    w2 = -1 if e % 2 else -L.legendre(2, o) if o > 1 else -1   # kronecker(2, o) for odd o: Jacobi symbol
    if o > 1:
        j = 1
        for p in primes(o): j *= L.legendre(2, p)**vp(o, p)
        w2 = -1 if e % 2 else -j
    s = -w2; a = m*m - n*n
    for p in primes(a): s *= -L.legendre(2, p)
    for p in primes(m*n):
        if p != 2 and vp(m*n, p) % 2: s *= L.legendre(-1, p)
    return s*bprod(m, n, 2)
if __name__ == '__main__':
    small = [(m, n) for m in range(2, 41) for n in range(1, m) if math.gcd(m, n) == 1 and (m - n) % 2]
    random.seed(4122026); big = []
    while len(big) < 150:
        m = random.randrange(2, 10**4); n = random.randrange(1, m)
        if math.gcd(m, n) == 1 and (m - n) % 2: big.append((m, n))
    for lab, P in (('all m<=40', small), ('150 random m<1e4', big)):
        res = {"E'": [0, 0, 0], "E''": [0, 0, 0]}; bad = []
        for m, n in P:
            for name, f in (("E'", wEp), ("E''", wEpp)):
                w = L.local_data(model(m, n, name))['w_local']
                if w is None: res[name][2] += 1
                elif w == f(m, n): res[name][0] += 1
                else: res[name][1] += 1; bad.append((name, m, n))
        print(lab, len(P), '[agree, disagree, not computable at 2 or 3]:', res, bad[:5])
