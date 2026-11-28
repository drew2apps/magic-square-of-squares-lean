# Copied into the repository by the integrator (I14, run 14); the absolute paths of the reviewer's scratch folder are replaced by paths relative to this file.
"""Written by an AI model (z29), not read by a person.
Non-trivial integer points with F0 = m^2v^2 + n^2u^2 and F8 = n^2v^2 + m^2u^2 both squares (uv != 0), by construction:
F0 square <=> r1 = mv/(nu) has 1 + r1^2 a square; F8 square <=> r2 = nv/(mu) likewise; then r1 r2 = (v/u)^2 and
r1/r2 = (m/n)^2. So pairs r1, r2 in R = {r > 0 : 1 + r^2 square} with r1 r2 a square give points. R from (a, b) <= A.
Then the lemmas of THEOREM_E_LEAN_READY.md that need F0, F8 only (L0c, L1, L2, L4, L5, L6), checked exactly."""
import sys, math, collections
from fractions import Fraction
from sympy import factorint
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))

def sqf(x): return math.prod(p for p, e in factorint(x).items() if e % 2)
def vp(x, p):
    k = 0
    while x % p == 0: x //= p; k += 1
    return k
def leg(a, q): return pow(a % q, (q - 1)//2, q) == 1
def isq(x): r = math.isqrt(x); return r if r*r == x else None
def qsqrt(fr):
    a, b = isq(fr.numerator), isq(fr.denominator)
    return None if a is None or b is None else Fraction(a, b)

def main(A, maxpts):
    R = set()
    for a in range(2, A + 1):
        for b in range(1, a):
            if math.gcd(a, b) == 1 and (a - b) % 2:
                r = Fraction(a*a - b*b, 2*a*b); R.add(r); R.add(1/r)
    buck = collections.defaultdict(list)
    for r in R: buck[sqf(r.numerator*r.denominator)].append(r)
    pts = set()
    for k, rs in buck.items():
        for i in range(len(rs)):
            for j in range(len(rs)):
                if i == j: continue
                r1, r2 = rs[i], rs[j]
                x = qsqrt(r1*r2); mn = qsqrt(r1/r2)
                if x is None or mn is None or x == 1: continue
                m, n = mn.numerator, mn.denominator
                if m <= n: continue
                v, u = x.numerator, x.denominator
                pts.add((m, n, u, v))
                if len(pts) >= maxpts: break
            if len(pts) >= maxpts: break
        if len(pts) >= maxpts: break
    c = collections.Counter(); fails = collections.Counter(); ex = {}
    def fail(name, d): fails[name] += 1; ex.setdefault(name, d)
    for m, n, u0, v in sorted(pts):
        for u in (u0, -u0):
            F0 = m*m*v*v + n*n*u*u; F8 = n*n*v*v + m*m*u*u
            f0, f8 = isq(F0), isq(F8); assert f0 and f8 and math.gcd(m, n) == 1 and math.gcd(u, v) == 1
            c['points'] += 1
            X0, X8 = f0 + m*v, f8 + n*v; N = m*n*X0*X8; mn_ = m*n
            fmn = factorint(mn_)
            if mn_ % 2:
                c['mn odd'] += 1
                ev = [x for x in (u, v) if x % 2 == 0]
                if not (len(ev) == 1 and ev[0] % 4 == 0): fail('L0c', (m, n, u, v))
                e2 = vp(N, 2)
                if not (e2 % 2 == 0 and (N >> e2) % 8 in (1, 7)): fail('L5', (m, n, u, v))
                if u % 2 == 0: c['L5 u even'] += 1; c['L5 u even, s = 2'] += vp(u, 2) == 2
                else: c['L5 v even'] += 1
            elif u % 2 and v % 2:
                c['L4'] += 1
                if not (mn_ % 4 == 0 and (vp(X0, 2) + vp(X8, 2)) % 2 == 1): fail('L4', (m, n, u, v))
            else: c['mn even, u or v even (L0(i) excludes via L)'] += 1
            for p in factorint(X0*X8):
                if p > 2 and mn_ % p:
                    c['L1'] += 1
                    if vp(X0, p) % 2 or vp(X8, p) % 2: fail('L1', (m, n, u, v, p))
            for p in fmn:
                if p > 2 and (u*v) % p:
                    c['L2'] += 1
                    if vp(X0, p) % 2 or vp(X8, p) % 2: fail('L2', (m, n, u, v, p))
            for q in factorint((m*m - n*n)*(m*m + n*n)):
                if q % 4 == 1:
                    c['L6'] += 1; c['L6 q|u'] += u % q == 0; e = vp(N, q)
                    if e % 2 or not leg(N // q**e, q): fail('L6', (m, n, u, v, q))
            Lf = (m + n)**2*(u - v)**2 + (m - n)**2*(u + v)**2
            if isq(Lf): c['L square too'] += 1
    print('pairs (a, b) <= %d: %d Pythagorean ratios, %d distinct points (m, n, u, v), each with both signs of u' % (A, len(R), len(pts)))
    print('cases: %s' % dict(c))
    print('failures: %s %s' % (dict(fails), ex))
    print('# matches' if not fails else '# DIFFERS')

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))
