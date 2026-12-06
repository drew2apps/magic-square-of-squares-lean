# Copied into the repository by the integrator (I14, run 14); the absolute paths of the reviewer's scratch folder are replaced by paths relative to this file.
"""Written by an AI model (z29), not read by a person.
Lemma-by-lemma test of THEOREM_E_LEAN_READY.md s3 at integer points, each lemma on the points that satisfy ITS
hypotheses only (not the full system), own code, box m <= H, |u| <= B, 0 <= v <= B (numpy search, exact checks).
Also L8's four identities (sympy) and the u = 0 boundary case (Y0 = 0)."""
import sys, math, collections
import numpy as np
from sympy import factorint, symbols, expand
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from my_cand import cand_prose, H2

def vp(x, p):
    if x == 0: return None
    k = 0
    while x % p == 0: x //= p; k += 1
    return k
def leg(a, q): return pow(a % q, (q - 1)//2, q) == 1
def sqf(x): return math.prod(p for p, e in factorint(x).items() if e % 2)

def main(H, B):
    c = collections.Counter(); fails = collections.Counter(); ex = {}
    U = np.arange(-B, B + 1, dtype=np.int64)[:, None]; V = np.arange(0, B + 1, dtype=np.int64)[None, :]
    G = np.gcd(U, V) == 1
    def issq(A):
        r = np.rint(np.sqrt(A.astype(np.float64))).astype(np.int64)
        ok = np.zeros(A.shape, dtype=bool)
        for d in (-1, 0, 1):
            ok |= (r + d)**2 == A
        return ok
    def fail(name, data):
        fails[name] += 1; ex.setdefault(name, data)
    for m in range(2, H + 1):
        for n in range(1, m):
            if math.gcd(m, n) != 1: continue
            F0 = m*m*V*V + n*n*U*U; F8 = n*n*V*V + m*m*U*U
            L = (m + n)**2*(U - V)**2 + (m - n)**2*(U + V)**2
            s0, s8, sL = issq(F0) & G, issq(F8) & G, issq(L) & G
            mn = m*n; fmn = factorint(mn); A, C = m*m - n*n, m*m + n*n
            Q = [q for q in factorint(A*C) if q % 4 == 1]
            # L0a, L3, L0d: L square only
            for i, j in zip(*np.nonzero(sL)):
                u, v = int(U[i, 0]), int(V[0, j]); c['pts L square'] += 1
                if mn % 2 == 0:
                    c['L0a'] += 1
                    if not (u % 2 and v % 2): fail('L0a', (m, n, u, v))
                elif (u + v) % 2:
                    c['L0d'] += 1
                    if not ((m - n) % 8 == 0 or (m + n) % 8 == 0): fail('L0d', (m, n, u, v))
                for p in fmn:
                    if p > 2 and (u*v) % p == 0:
                        c['L3'] += 1
                        if p % 8 not in (1, 7): fail('L3', (m, n, u, v, p))
            # L1 (F0 only), L0b
            for i, j in zip(*np.nonzero(s0)):
                u, v = int(U[i, 0]), int(V[0, j]); f0 = math.isqrt(m*m*v*v + n*n*u*u); X0 = f0 + m*v
                for p in factorint(X0):
                    if p > 2 and mn % p:
                        c['L1'] += 1
                        if vp(X0, p) % 2: fail('L1', (m, n, u, v, p))
                if m % 2 == 0 and u % 2 and v % 2:
                    c['L0b'] += 1
                    if m % 4: fail('L0b', (m, n, u, v))
            # F0 and F8: L0c, L2, L4, L5, L6
            for i, j in zip(*np.nonzero(s0 & s8)):
                u, v = int(U[i, 0]), int(V[0, j]); c['pts F0,F8 squares'] += 1
                f0 = math.isqrt(m*m*v*v + n*n*u*u); f8 = math.isqrt(n*n*v*v + m*m*u*u)
                X0, X8 = f0 + m*v, f8 + n*v; N = mn*X0*X8
                if u == 0: c['u = 0 points'] += 1
                if v == 0: c['v = 0 points'] += 1
                if u*v: c['pts F0,F8 with uv != 0'] += 1; c['L5 uv!=0'] += (mn % 2 == 1); c['L6 uv!=0'] += len(Q)
                if mn % 2 == 1:
                    c['L0c'] += 1
                    ev = [x for x in (u, v) if x % 2 == 0]
                    if not (len(ev) == 1 and ev[0] % 4 == 0): fail('L0c', (m, n, u, v))
                    c['L5'] += 1; e2 = vp(N, 2)
                    if not (e2 % 2 == 0 and (N >> e2) % 8 in (1, 7)): fail('L5', (m, n, u, v))
                    if u % 2 == 0: c['L5 u even'] += 1; c['L5 s=2'] += (u != 0 and vp(u, 2) == 2)
                    else: c['L5 v even'] += 1
                else:
                    if u % 2 and v % 2:
                        c['L4'] += 1
                        if not (mn % 4 == 0 and (vp(X0, 2) + vp(X8, 2)) % 2 == 1): fail('L4', (m, n, u, v))
                for p in fmn:
                    if p > 2 and (u*v) % p:
                        c['L2'] += 1
                        if vp(X0, p) % 2 or vp(X8, p) % 2: fail('L2', (m, n, u, v, p))
                for q in Q:
                    c['L6'] += 1; e = vp(N, q)
                    if e % 2 or not leg(N // q**e, q): fail('L6', (m, n, u, v, q))
                    c['L6 q|u'] += (u % q == 0)
                # full theorem where L, U are squares too
                if sL[i, j]:
                    Uf = (m - n)**2*(u - v)**2 + (m + n)**2*(u + v)**2
                    if math.isqrt(Uf)**2 == Uf:
                        c['pts all four'] += 1
                        if not (H2(m, n) and sqf(N) in cand_prose(m, n)): fail('Theorem', (m, n, u, v))
    print('box m <= %d, |u|, v <= %d: cases %s' % (H, B, dict(c)))
    print('failures: %s; first examples: %s' % (dict(fails), ex))
    # L8 identities
    M_, N_, u_, v_ = symbols('M N u v')
    m_, n_ = symbols('m n')
    F0 = lambda m, n, u, v: m**2*v**2 + n**2*u**2
    F8 = lambda m, n, u, v: n**2*v**2 + m**2*u**2
    Lf = lambda m, n, u, v: (m + n)**2*(u - v)**2 + (m - n)**2*(u + v)**2
    Uf = lambda m, n, u, v: (m - n)**2*(u - v)**2 + (m + n)**2*(u + v)**2
    a = (m_ + n_, m_ - n_, u_ + v_, u_ - v_)
    ids = [expand(F0(*a) - Lf(m_, n_, u_, v_)), expand(F8(*a) - Uf(m_, n_, u_, v_)), expand(Lf(*a) - 16*F0(m_, n_, u_, v_)), expand(Uf(*a) - 16*F8(m_, n_, u_, v_))]
    print('L8 identities:', [x == 0 for x in ids])
    print('# matches' if not fails and all(x == 0 for x in ids) else '# DIFFERS')

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))
