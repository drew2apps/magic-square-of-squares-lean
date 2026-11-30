# Written by an AI model, not read by a person.
"""7G-B2 (first step = one p-adic logarithm, exact): test of the lifting-the-exponent formula in Z[i].

For primes p != q, both 1 mod 4, pi | p, w = sigma/conj(sigma):
  D  = order of w modulo pi (D | p - 1),   nu = v_pi(w^D - 1) >= 1,   p^nu <= |Im sigma^D| < q^(D/2);
  v_pi(w^n - 1) = nu + v_p(n) if D | n, and 0 otherwise;
  v_pi(w^n - zeta) <= nu + v_p(n) for zeta in {1, -1, i, -i}.
Every valuation is computed by exact division in Z[i] (v_pi(w^n - zeta) = v_pi(sigma^n - zeta conj(sigma)^n)).
Also prints, for comparison, the size of the bound that Yu's theorem (n = 2) would give for the same quantity
(floating point, 3 significant digits; the comparison is not part of the test).

Run from the repository root:  python3 -I experiments/research-pairing/seven_goal_baker/lte_first_step.py
"""
import sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bk
from bk import gmul, gconj, gauss_prime, gval, vint, gdivides

PR = [r for r in range(5, 200, 4) if all(r % d for d in range(3, int(r**0.5) + 1, 2))]
UNITS = [(1, 0), (-1, 0), (0, 1), (0, -1)]
NMAX = 240

ok = True
print("Written by an AI model, not read by a person.")
cases = 0; pairs = 0; eq_cases = 0
nu_hist = {}
big = []
worst = 0.0
for p in PR:
    pi = gauss_prime(p)
    for q in PR:
        if q == p: continue
        for sg in (gauss_prime(q), gconj(gauss_prime(q))):
            pairs += 1
            D, nu, im = bk.order_level(pi, p, sg)
            if (p - 1) % D: ok = False
            if not (p**nu <= im and im*im < q**D): ok = False
            nu_hist[nu] = nu_hist.get(nu, 0) + 1
            if nu >= 2: big.append((p, q, D, nu))
            worst = max(worst, nu*math.log(p)/(D*math.log(q)/2))
            ns = list(range(1, NMAX + 1))
            for extra in (D*p, 2*D*p):
                if extra <= 3000: ns.append(extra)
            top = max(ns)
            sp = bk.gpowers(sg, top)
            for n in ns:
                a = sp[n]; b = gconj(a)
                for z in UNITS:
                    d = (a[0] - (z[0]*b[0] - z[1]*b[1]), a[1] - (z[0]*b[1] + z[1]*b[0]))
                    if d == (0, 0): ok = False; continue
                    v = gval(d, pi)
                    cases += 1
                    if v > nu + vint(n, p): ok = False
                    if z == (1, 0):
                        eq_cases += 1
                        want = nu + vint(n, p) if n % D == 0 else 0
                        if v != want: ok = False
print("primes 1 mod 4 below 200:", len(PR))
print("ordered triples (p, q, orientation of sigma):", pairs)
print("cases (p, q, sigma, n, zeta) with the inequality v <= nu + v_p(n) tested:", cases)
print("cases with zeta = 1 (exact formula tested):", eq_cases)
print("distribution of nu over the triples:", dict(sorted(nu_hist.items())))
print("triples with nu >= 2 (p, q, D, nu), each prime pair appears for both orientations:", sorted(set(big)))
print("largest value of nu log p / ((D/2) log q) (must be <= 1): %.3f" % worst)

# comparison with Yu's theorem for n = 2 numbers (w and a root of unity), d = 2, e_P = f_P = 1; not a test
def yu_C(n, d, p):
    return (16*math.e*d)**(2*n + 2) * n**2.5 * math.log(2*n*d) * math.log(2*d) * p / math.log(p)**2
for (p, q, lmax) in [(5, 13, 10), (13, 5, 10), (5, 1000033, 10**6), (97, 101, 10**6)]:
    hw = 0.5*math.log(q); hz = 1/(16*math.e**2*4)
    yu = yu_C(2, 2, p)*hw*hz*math.log(max(3, 4*lmax))
    triv = (p - 1)*math.log(q)/(2*math.log(p)) + math.log(4*lmax)/math.log(p)
    print("p = %d, q = %d, exponent 4l <= %d: Yu (n = 2) gives v < %.3g ; 7G-B2 gives v <= %.3g" % (p, q, 4*lmax, yu, triv))
print("# matches" if ok else "# DIFFERS")
