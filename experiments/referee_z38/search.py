"""Written by an AI model (z38), not read by a person.

Independent exact search: for e = p^k q^l (p != q primes = 1 mod 4, p, q < BOUND), is there a seven-square
configuration e^2, e^2 +- a, e^2 +- b, e^2 +- (a+b)?  X = {x > 0 : e^2 + x, e^2 - x both squares} is computed as
{|Im(G^2)| : G = pi^j pibar^{2k-j} sigma^h sigmabar^{2l-h}} (validated against brute force for small e), and a
solution is x1 + x2 = x3 with x1, x2, x3 in X (x1 = x2 allowed).  No shape theory is used.

usage: python3 -I search.py BOUND k l      (controls run first)
"""
import sys
from math import isqrt
import sympy

def gmul(x, y): return (x[0]*y[0] - x[1]*y[1], x[0]*y[1] + x[1]*y[0])
def gpow(x, n):
    r = (1, 0)
    while n:
        if n & 1: r = gmul(r, x)
        x = gmul(x, x); n >>= 1
    return r
def gprime(p):
    for a in range(1, isqrt(p) + 1):
        b = isqrt(p - a*a)
        if a*a + b*b == p and b > 0: return (a, b)
def conj(x): return (x[0], -x[1])

def Xset(p, k, q, l):
    pi = gprime(p); pib = conj(pi); sg = gprime(q); sgb = conj(sg)
    PP = [gmul(gpow(pi, j), gpow(pib, 2*k - j)) for j in range(2*k + 1)]
    SS = [gmul(gpow(sg, h), gpow(sgb, 2*l - h)) for h in range(2*l + 1)]
    X = set()
    for a in PP:
        for b in SS:
            G = gmul(a, b)
            G2 = gmul(G, G)
            if G2[1] != 0: X.add(abs(G2[1]))
    return X

def brute(e):
    E2 = e*e; out = set()
    for t in range(0, e):
        x = E2 - t*t
        s2 = E2 + x
        r = isqrt(s2)
        if r*r == s2: out.add(x)
    return out

def has_triple(X):
    Xs = sorted(X)
    for i, x1 in enumerate(Xs):
        for x2 in Xs[i:]:
            if x1 + x2 in X: return (x1, x2, x1 + x2)
    return None

def min_miss(X):
    Xs = sorted(X); best = None
    for x1 in Xs:
        for x2 in Xs:
            for x3 in Xs:
                d = abs(x1 + x2 - x3)
                if best is None or d < best: best = d
    return best

if __name__ == "__main__":
    BOUND, k, l = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    # controls
    for (p, kk, q, ll) in [(5, 2, 13, 1), (13, 2, 5, 1), (5, 4, 13, 1), (5, 1, 13, 4), (5, 3, 17, 2), (17, 2, 5, 3)]:
        e = p**kk * q**ll
        assert Xset(p, kk, q, ll) == brute(e), (p, kk, q, ll)
    X425 = Xset(5, 2, 17, 1)
    assert 97104 in X425 and 138600 in X425
    print("control: X = brute force for 6 centre roots up to", 5*13**4, "; e = 425: |X| =", len(X425),
          "min |x1+x2-x3| =", min_miss(X425))
    # planted control: add x1 + x2 to one X and check detection
    Xp = Xset(13, k, 29, l); xs = sorted(Xp)
    planted = set(Xp) | {xs[0] + xs[-1]}
    assert has_triple(Xp) is None and has_triple(planted) is not None
    print("planted control (13, 29): detected", has_triple(planted))
    primes = [p for p in sympy.primerange(5, BOUND) if p % 4 == 1]
    n = 0; hits = []
    for p in primes:
        for q in primes:
            if p == q: continue
            n += 1
            t = has_triple(Xset(p, k, q, l))
            if t: hits.append((p, q, t))
    print("e = p^%d q^%d, p != q < %d, both = 1 mod 4: %d ordered pairs, solutions: %d %s" % (k, l, BOUND, n, len(hits), hits[:5]))
