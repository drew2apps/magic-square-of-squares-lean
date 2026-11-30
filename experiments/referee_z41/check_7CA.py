"""Written by an AI model (z41), not read by a person.

Fresh check of statement 7C-A (a), (b) (review z41).  For binomials X^N - s Y^N (N even, s = +-1, N <= 48), every prime
p = 1 mod 4 below 3000 (pi = a + bi, both orientations) and every prime q = 1 mod 4 below 400 (q != p):
  (a) each factor value Psi(pi, pibar) is unit * (1+i)^e * cont * F(a, b) with F(a, b) a non-zero rational integer
      and |F| <= Lsum p^(deg/2) / cont   (checked exactly in squared form);
  (b) let v = v_q(B(pi, pibar)) (as a rational integer up to unit and 1+i: B is real or imaginary or (1+-i) real);
      if q does not divide N: exactly one F_i has v_q(F_i) > 0, and v_q(F_i) = v;
      if q divides N: count how often two or more F_i are divisible by q (the case 7C-A (b) excludes).
Exact integers; the factors come from PARI nffactor (z41lib), not from the authors' sympy code.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import z41lib as Z
P = Z.P

def primes1(lo, hi):
    return [r for r in range(lo, hi) if r % 4 == 1 and all(r % d for d in range(2, int(r**0.5) + 1))]
def two_sq(p):
    for a in range(1, int(p**0.5) + 1):
        b2 = p - a*a; b = int(round(b2**0.5))
        if b*b == b2 and b > 0: return (a, b)
def vq(n, q):
    n = abs(n); v = 0
    while n % q == 0: n //= q; v += 1
    return v
def ev(F, a, b):
    return int(P.subst(P.subst(F, Z.A, a), Z.B, b))
def gpow(u, n):
    r = (1, 0)
    for _ in range(n): r = (r[0]*u[0] - r[1]*u[1], r[0]*u[1] + r[1]*u[0])
    return r

PS = primes1(5, 3000); QS = primes1(5, 400)
binoms = [(N, s) for N in range(2, 49, 2) for s in (1, -1)]
stats = dict(values=0, bound_fail=0, zero=0, trig=0, one=0, notone=0, vmismatch=0, trig_qN=0, multi_qN=0)
for N, s in binoms:
    fs = Z.factors(N, s)
    # polynomial identity: product of the forms times constants equals B; checked numerically below through v_q
    for p in PS:
        a0, b0 = two_sq(p)
        for (a, b) in ((a0, b0), (a0, -b0)):
            vals = []
            for d, L, F, cont in fs:
                f = ev(F, a, b); stats['values'] += 1
                if f == 0: stats['zero'] += 1
                if f*f*cont*cont > L*L*p**d: stats['bound_fail'] += 1
                vals.append(f)
            x = gpow((a, b), N); y = gpow((a, -b), N)
            Bre, Bim = x[0] - s*y[0], x[1] - s*y[1]
            Bint = Bre if Bre != 0 else Bim       # B is real, imaginary or (1+-i) times an integer: |Bre| = |Bim| then
            for q in QS:
                if q == p: continue
                v = vq(Bint, q)
                if v == 0: continue
                divs = [vq(f, q) for f in vals]
                hit = [t for t in divs if t > 0]
                if N % q:
                    stats['trig'] += 1
                    if len(hit) == 1:
                        stats['one'] += 1
                        if hit[0] != v: stats['vmismatch'] += 1
                    else: stats['notone'] += 1
                else:
                    stats['trig_qN'] += 1
                    if len(hit) >= 2: stats['multi_qN'] += 1
print("binomials", len(binoms), "primes p", len(PS), "primes q", len(QS))
for kk, vv in stats.items(): print(kk, vv)
ok = (stats['bound_fail'] == 0 and stats['zero'] == 0 and stats['notone'] == 0 and stats['vmismatch'] == 0
      and stats['trig'] > 1000 and stats['multi_qN'] > 0)
print("# matches" if ok else "# DIFFERS")
