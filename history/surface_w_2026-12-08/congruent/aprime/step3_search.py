# Written with Claude (an AI model). Tier D. push2_aprime step 2b: rational points on the sub-systems of the e = 1
# condition, for tau in T'.  sigma = p + i q, 0 <= q <= p <= H, gcd(p, q) = 1 (every sigma up to the units and
# conjugation, which preserve every system below); t1 + i t2 = sigma^2 (so Wt is a square automatically).
#   S1 = {(*)}           : F = Z1 Z2 = s1^2 sigma^4 - s2^2 conj(sigma)^4 a square in Q(i)  (genus 5, = S0 in sigma)
#   X12 = {C1, C2}       : C1, C2 squares (any class e)                                   (genus 5)
#   S2 = X12 & (*)       : (genus 9);  S3 = S2 + C3;  S4 = S2 + C4.
# Also S0t = {(t1:t2) : Z1 Z2 in Q(i)^2} with t1, t2 coprime, |t1|, |t2| <= HT (genus 1, no Wt).
# For every point found on X12 the class e is computed two ways (Gaussian-square test, gcd form core gcd(ab, t1 t2)).
# Usage: step3_search.py H HT r,s [r,s ...]   (prints one line per tau, JSON lines to stdout)
import sys, json
from math import gcd, isqrt
import numpy as np
sys.dont_write_bytecode = True
PR = [p for p in range(1009, 4000) if all(p % k for k in range(2, int(p**.5) + 1))][:24]
QR = {m: np.zeros(m, dtype=bool) for m in PR}
for m in PR: QR[m][(np.arange(m, dtype=np.int64)**2) % m] = True
def issq(n): return n >= 0 and isqrt(n)**2 == n
def core(n):
    n = abs(n); c = 1; d = 2
    while d * d <= n:
        k = 0
        while n % d == 0: n //= d; k += 1
        if k % 2: c *= d
        d += 1
    return c * n
def gsq(x, y):
    """x + iy a square in Q(i)?"""
    if x == 0 and y == 0: return True
    w2 = x*x + y*y; w = isqrt(w2)
    if w*w != w2: return False
    v = 2*(w + x) if w + x != 0 else 2*(x - w)
    return issq(abs(v))
def grid(H):
    P, Q = np.meshgrid(np.arange(1, H + 1, dtype=np.int64), np.arange(0, H + 1, dtype=np.int64), indexing='ij')
    P, Q = P.ravel(), Q.ravel()
    k = (Q <= P) & (np.gcd(P, Q) == 1)
    return P[k], Q[k]
def sieve_mask(T1, T2, forms, nprimes):
    """forms: list of functions (t1m, t2m, m) -> value mod m; keep if all are squares mod m for the first nprimes primes"""
    keep = np.ones(T1.shape, dtype=bool)
    for m in PR[:nprimes]:
        t1, t2 = T1 % m, T2 % m
        for f in forms:
            keep &= QR[m][f(t1, t2, m)]
    return keep
def run(r, s, H, HT, PQ, TT):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s; ab = a*b
    P, Q = PQ
    T1 = P*P - Q*Q; T2 = 2*P*Q          # |T| <= 2 H^2 fits int64
    C1f = lambda t1, t2, m: ((a*a % m) * (t1*t1 % m) + (b*b % m) * (t2*t2 % m)) % m
    C2f = lambda t1, t2, m: ((b*b % m) * (t1*t1 % m) + (a*a % m) * (t2*t2 % m)) % m
    C12f = lambda t1, t2, m: (C1f(t1, t2, m) * C2f(t1, t2, m)) % m
    out = dict(tau=[r, s], H=H, HT=HT, S1=[], X12=[], S2=[], S3=[], S4=[], S0t=[])
    # X12
    idx = np.nonzero(sieve_mask(T1, T2, [C1f, C2f], 14))[0]
    for j in idx:
        p, q = int(P[j]), int(Q[j]); t1, t2 = p*p - q*q, 2*p*q
        C1 = a*a*t1*t1 + b*b*t2*t2; C2 = b*b*t1*t1 + a*a*t2*t2
        if not (issq(C1) and issq(C2)): continue
        Fx, Fy = ab*(t1*t1 - t2*t2), (a*a + b*b)*t1*t2
        e1 = gsq(Fx, Fy); eg = core(gcd(ab, t1*t2)) if t1*t2 else None
        C3 = N**4*(t1*t1 + t2*t2) + 2*ab*t1*t2; C4 = N**4*(t1*t1 + t2*t2) - 2*ab*t1*t2
        C3 = N*N*(t1*t1 + t2*t2) + 2*ab*t1*t2; C4 = N*N*(t1*t1 + t2*t2) - 2*ab*t1*t2
        rec = dict(p=p, q=q, t1=t1, t2=t2, e_is_1=e1, e_gcd=eg, C3=issq(C3), C4=issq(C4))
        out['X12'].append(rec)
        if e1:
            out['S2'].append(rec)
            if rec['C3']: out['S3'].append(rec)
            if rec['C4']: out['S4'].append(rec)
    # S1 (Y_tau)
    idx = np.nonzero(sieve_mask(T1, T2, [C12f], 22))[0]
    for j in idx:
        p, q = int(P[j]), int(Q[j]); t1, t2 = p*p - q*q, 2*p*q
        Fx, Fy = ab*(t1*t1 - t2*t2), (a*a + b*b)*t1*t2
        if gsq(Fx, Fy): out['S1'].append(dict(p=p, q=q, t1=t1, t2=t2))
    # S0t (t-coordinates, no Wt)
    T1t, T2t = TT
    idx = np.nonzero(sieve_mask(T1t, T2t, [C12f], 22))[0]
    for j in idx:
        t1, t2 = int(T1t[j]), int(T2t[j])
        Fx, Fy = ab*(t1*t1 - t2*t2), (a*a + b*b)*t1*t2
        if gsq(Fx, Fy): out['S0t'].append([t1, t2])
    return out
if __name__ == '__main__':
    H, HT = int(sys.argv[1]), int(sys.argv[2])
    PQ = grid(H)
    A, B = np.meshgrid(np.arange(0, HT + 1, dtype=np.int64), np.arange(-HT, HT + 1, dtype=np.int64), indexing='ij')
    A, B = A.ravel(), B.ravel(); k = (np.gcd(A, B) == 1) & ((A > 0) | (B > 0)); TT = (A[k], B[k])
    for arg in sys.argv[3:]:
        r, s = map(int, arg.split(','))
        o = run(r, s, H, HT, PQ, TT)
        print(json.dumps(o), flush=True)
