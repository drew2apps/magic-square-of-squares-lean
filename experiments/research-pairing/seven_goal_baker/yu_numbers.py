# Written by an AI model, not read by a person.
"""Numbers for BAKER.md: the explicit constants of 7G-B5 (Yu's theorem, n = 3 numbers, field Q(i)), the bound
K0(p, q) for sample pairs, what it gives when only p is fixed, and the archimedean numbers of section 4.

Yu's theorem is used in the form of Gherga-Siksek, arXiv:2207.14492, Theorem 5.4 (opened on 28 Nov 2026):
  ord_P(a1^b1 ... an^bn - 1) < (16 e D)^(2n+2) n^(5/2) log(2nD) log(2D) e_P^n p^f / (f log p)^2 * h1 ... hn * log B,
  hj = max(h(aj), 1/(16 e^2 D^2)), B = max(|bj|, 3);  here D = 2, e_P = f = 1.
The archimedean bound is Yamada, arXiv:1906.00419v5, Theorem 1.2 (opened on 28 Nov 2026):
  log|b2 log(alpha) - b1 pi i/2| > -(2.76701 a + 0.12945) h^2,  a = 9 pi + 2 D h(alpha), D = 1 here,
  b' = |b1|/a + |b2|/(9 pi),  h = max(17, D, D(log b' + 2.96) + 0.01).

nu_p(q) = v_pi((sigma/conj sigma)^D - 1) is computed exactly (modulo p^6 through Z[i] -> Z/p^6, pi -> 0; for
primes below 200 it is compared with bk.order_level, which divides in Z[i]).  Everything else is floating point
and printed with 3 significant digits; the only tests are consistency checks of the fixed-point computation
(the printed K0 satisfies the defining inequality and 1.001 K0 + 1 does not) and the two computations of nu.

Run from the repository root:  python3 -I experiments/research-pairing/seven_goal_baker/yu_numbers.py
"""
import sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bk
from bk import gauss_prime, gconj

ok = True
print("Written by an AI model, not read by a person.")
E = math.e
def CY(p, n=3, D=2):
    return (16*E*D)**(2*n + 2) * n**2.5 * math.log(2*n*D) * math.log(2*D) * p / math.log(p)**2

def nu_mod(p, q, prec=6):
    """nu_p(q) by modular arithmetic: Z[i] -> Z/p^prec with pi -> 0 (i -> r, r = -a/b mod p lifted by Newton)."""
    a, b = gauss_prime(p)
    M = p**prec
    r = (-a*pow(b, -1, p)) % p
    for _ in range(prec.bit_length() + 1):
        r = (r - (r*r + 1)*pow(2*r, -1, M)) % M
    assert (r*r + 1) % M == 0 and (a + b*r) % p == 0
    c, d = gauss_prime(q)
    w = (c + d*r)*pow(c - d*r, -1, M) % M
    # order of w modulo p: remove prime factors of p - 1
    D = p - 1
    n = p - 1; f = 2; fac = []
    while f*f <= n:
        if n % f == 0:
            fac.append(f)
            while n % f == 0: n //= f
        f += 1
    if n > 1: fac.append(n)
    for f in fac:
        while D % f == 0 and pow(w, D//f, p) == 1: D //= f
    x = (pow(w, D, M) - 1) % M
    assert x != 0
    v = 0
    while x % p == 0: x //= p; v += 1
    return D, v

def nu(p, q):
    global ok
    D, v = nu_mod(p, q)
    if p < 200 and q < 200:
        a = bk.order_level(gauss_prime(p), p, gauss_prime(q))
        b = bk.order_level(gauss_prime(p), p, gconj(gauss_prime(q)))
        if a[:2] != b[:2] or a[:2] != (D, v): ok = False
    return v

def rhs(K, p, q, N):
    Cs = max(CY(p), CY(q))*0.25*math.log(p)*math.log(q)
    return Cs*(math.log(9) + 1.5*N + 3*math.log(4*K))*math.log(4*K)

def K0(p, q):
    N = nu(p, q)*math.log(p) + nu(q, p)*math.log(q)
    K = 1e40
    for _ in range(200):
        K = rhs(K, p, q, N)/2
    global ok
    if not (2*K <= rhs(K, p, q, N)*(1 + 1e-9)): ok = False
    K2 = 1.001*K + 1
    if 2*K2 < rhs(K2, p, q, N): ok = False
    return K, N

print("Yu's constant C_Y(p) = (32e)^8 3^(5/2) log 12 log 4 p/(log p)^2:")
for p in (5, 13, 17, 97, 1000033):
    print("   p = %-8d C_Y = %.3g" % (p, CY(p)))
print()
print("7G-B5: bound K0(p, q) for max(k, l), and what the sweeps leave (HC2: min(p^k, q^l) > 10^9):")
print("   p    q   nu_p(q) nu_q(p)   K0(p,q)    least k with p^k > 10^9   least l with q^l > 10^9")
for (p, q) in [(5, 13), (5, 17), (13, 17), (5, 29), (13, 73), (41, 37), (89, 97), (5, 1000033), (1000033, 1000037)]:
    K, N = K0(p, q)
    kmin = math.floor(9*math.log(10)/math.log(p)) + 1
    lmin = math.floor(9*math.log(10)/math.log(q)) + 1
    print("   %-8d %-8d %d %d   %.3g   %d   %d" % (p, q, nu(p, q), nu(q, p), K, kmin, lmin))
print()
print("Only p fixed, side support (h = 0), cos-sin type (j <= k/4): 7G-B6 gives")
print("   l < C_Y(p) (log 9 + 2 j log p) (log p) (k log p + 0.55) log(4 K) / (4 (4k - 2j)),  K = max(k, l);")
print("   compare with the trivial l < k log p / log 5 (from q^l < p^k, q >= 5):")
for (p, k, j) in [(73, 5, 1), (5, 13, 1), (5, 100, 1), (5, 10**6, 1), (5, 10**18, 1), (5, 10**21, 1), (5, 10**24, 1)]:
    Kmax = k*math.log(p)/math.log(5)
    yu = CY(p)*(math.log(9) + 2*j*math.log(p))*math.log(p)*(k*math.log(p) + 0.55)*math.log(4*Kmax)/(4*(4*k - 2*j))
    print("   p = %d, k = %.3g, j = %d:  Yu-bound for l: %.3g ;  trivial bound: %.3g" % (p, k, j, yu, Kmax))
print()
print("Section 4 (archimedean).  Yamada's bound for Lambda_1 = 12k log z - b1 pi i/2, z = pi/conj(pi), |b1| <= 24k + 2:")
print("   |T(z)| >= |z^(12k) - b|/(2 pi) >= |Lambda_1|/pi^2 > exp(-(2.76701 a + 0.12945) h^2)/pi^2")
for (p, k) in [(5, 5), (73, 5), (5, 100), (5, 10**5), (5, 10**7), (5, 10**12)]:
    a = 9*math.pi + math.log(p)
    bp = (24*k + 2)/a + 12*k/(9*math.pi)
    h = max(17.0, 1.0, math.log(bp) + 2.96 + 0.01)
    ex = (2.76701*a + 0.12945)*h*h + 2*math.log(math.pi)
    thr = ex/(2*math.log(p))
    print("   p = %d, k = %.3g: h = %.3g, log(1/|T(z)|) < %.4g = %.4g log p ; weaker than the known |T(z)| >= p^(-2j)/3"
          " (7C-B) unless j > %.4g : %s" % (p, k, h, ex, ex/math.log(p), thr,
          "weaker for every j <= k/4" if k/4 <= thr else "stronger for the j above that"))
print("   elementary bound when T has no root on the circle (7G-B4): |T(z)| >= 1/(8k - 2j); e.g. (k, j) = (5, 1): 1/38")
print("# matches" if ok else "# DIFFERS")
