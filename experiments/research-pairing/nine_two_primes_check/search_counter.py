"""Written by an AI model, not read by a person.
Attempt to refute Lemma X / Lemma H(b) of NINE_TWO_PRIMES_ALL.md by a search for exact solutions of the relations,
with pi, sigma any Gaussian integers (prime OR composite) such that pi, pibar, sigma, sigmabar are pairwise coprime
(the proofs use nothing else).  pi, sigma run over the primitive a + bi (a > b > 0, gcd(a, b) = 1, a + b odd) with
norm <= NMAX and coprime norms; exponents 1 <= k, l <= KMAX; all supports X1 = (k, l), X2 = (k, -l), S1 = (k, beta),
S2 = (alpha, +-l).  With x(v) = Im(G_v^2):
  type T (hypothesis of Lemma X(i) / second hypothesis of Lemma H):  x(S1) = c1 x(X1) + c2 x(X2), c1, c2 in {+-1, +-2};
  type U (Lemma X(ii) / first hypothesis of Lemma H):               x(S2) = +- x(X1) +- x(X2).
(Signs s_x are absorbed in the coefficients.)  A solution of type T AND of type U with the same (pi, sigma, k, l) is a
situation where Lemma H(b) claims  N(pi)^{2k-2g} <= 7 N(sigma)^h;  a violation would refute it.  Every single solution
found is used to test Lemma X on a true solution: T = lambda * pibar^{4k} resp. U = mu * sigma^{4l} with lambda, mu
non-zero rational integers.  Finding nothing proves nothing; the size of the search is printed.
Run from the repository root:  python3 -I experiments/research-pairing/nine_two_primes_check/search_counter.py  (about 1 min)
"""
import sys, pathlib
from math import gcd, isqrt
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from h_common import gmul, gpow, gadd, gsc, gsub, conj, norm, divides

def is_prime(n): return n > 1 and all(n % r for r in range(2, isqrt(n) + 1))
def elements(nmax):
    out = []
    for a in range(2, isqrt(nmax) + 1):
        for b in range(1, a):
            if gcd(a, b) == 1 and (a + b) % 2 == 1 and a*a + b*b <= nmax: out.append((a, b))
    return sorted(out, key=norm)

ok = True
tot = dict(pairs=0, configs=0, tests_T=0, tests_U=0)
solT = []; solU = []; both = []
def run(nmax, kmax):
    E = elements(nmax)
    powc = {}
    def A(x, k, al):      # x^{2(k+al)} xbar^{2(k-al)}
        key = (x, k, al)
        if key not in powc: powc[key] = gmul(gpow(x, 2*(k + al)), gpow(conj(x), 2*(k - al)))
        return powc[key]
    for pi in E:
        for si in E:
            if gcd(norm(pi), norm(si)) != 1: continue
            tot['pairs'] += 1
            for k in range(1, kmax + 1):
                for l in range(1, kmax + 1):
                    tot['configs'] += 1
                    x1 = gmul(A(pi, k, k), A(si, l, l))[1]; x2 = gmul(A(pi, k, k), A(si, l, -l))[1]
                    tT = {c1*x1 + c2*x2: (c1, c2) for c1 in (1, -1, 2, -2) for c2 in (1, -1, 2, -2)}
                    tU = {c1*x1 + c2*x2: (c1, c2) for c1 in (1, -1) for c2 in (1, -1)}
                    hT = []; hU = []
                    for be in range(-l + 1, l):
                        tot['tests_T'] += 1
                        xs = gmul(A(pi, k, k), A(si, l, be))[1]
                        if xs in tT: hT.append((be, tT[xs]))
                    for al in range(0, k):
                        for eps in ((1,) if al == 0 else (1, -1)):
                            tot['tests_U'] += 1
                            xs = gmul(A(pi, k, al), A(si, l, eps*l))[1]
                            if xs in tU: hU.append((al, eps, tU[xs]))
                    for be, (c1, c2) in hT:
                        solT.append((pi, si, k, l, be, c1, c2))
                    for al, eps, (c1, c2) in hU:
                        solU.append((pi, si, k, l, al, eps, c1, c2))
                    for be, cT in hT:
                        for al, eps, cU in hU: both.append((pi, si, k, l, be, al, eps, cT, cU))
RANGES = [(4000, 2), (1000, 3), (200, 5), (60, 8)]
for nmax, kmax in RANGES: run(nmax, kmax)
solT = sorted(set(solT)); solU = sorted(set(solU)); both = sorted(set(both))
print('ranges (norm bound, exponent bound):', RANGES)
print('ordered coprime pairs (with repetition over the ranges): %d; (pi, sigma, k, l): %d; type-T tests: %d; type-U tests: %d'
      % (tot['pairs'], tot['configs'], tot['tests_T'], tot['tests_U']))
print('distinct exact solutions of type T: %d, of type U: %d, of both at once: %d' % (len(solT), len(solU), len(both)))
# Lemma X on the true single solutions
for (pi, si, k, l, be, c1, c2) in solT:
    # relation x(S1) - c1 x(X1) - c2 x(X2) = 0:  T = sum c_x sigma^{2(l+b)} sigmabar^{2(l-b)}
    f = lambda b: gmul(gpow(si, 2*(l + b)), gpow(conj(si), 2*(l - b)))
    T = gadd(f(be), gsc(-c1, f(l)), gsc(-c2, f(-l)))
    lam_ok = T != (0, 0) and divides(gpow(conj(pi), 4*k), T)
    if lam_ok:
        q = gmul(T, gpow(pi, 4*k)); n = norm(pi)**(4*k); lam = (q[0] // n, q[1] // n); lam_ok = lam[1] == 0 and lam[0] != 0
    ok &= lam_ok
    h = l - abs(be)
    print('  T: pi=%s (N=%d%s) sigma=%s (N=%d%s) k=%d l=%d beta=%d: x(S1) = %d x(X1) + %d x(X2); Lemma X(i) holds: %s; lambda = %s'
          % (pi, norm(pi), '' if is_prime(norm(pi)) else ', composite', si, norm(si), '' if is_prime(norm(si)) else ', composite',
             k, l, be, c1, c2, lam_ok, lam[0] if lam_ok else None))
for (pi, si, k, l, al, eps, c1, c2) in solU:
    f = lambda a, b: gsc(1 if b == -l else -1, gmul(gpow(pi, 2*(k + a)), gpow(conj(pi), 2*(k - a))) if b == -l
                     else gmul(gpow(pi, 2*(k - a)), gpow(conj(pi), 2*(k + a))))
    U = gadd(f(al, eps*l), gsc(-c1, f(k, l)), gsc(-c2, f(k, -l)))
    mu_ok = U != (0, 0) and divides(gpow(si, 4*l), U)
    if mu_ok:
        q = gmul(U, gpow(conj(si), 4*l)); n = norm(si)**(4*l); mu = (q[0] // n, q[1] // n); mu_ok = mu[1] == 0 and mu[0] != 0
    ok &= mu_ok
    print('  U: pi=%s (N=%d%s) sigma=%s (N=%d%s) k=%d l=%d S2=(%d,%d): x(S2) = %d x(X1) + %d x(X2); Lemma X(ii) holds: %s; mu = %s'
          % (pi, norm(pi), '' if is_prime(norm(pi)) else ', composite', si, norm(si), '' if is_prime(norm(si)) else ', composite',
             k, l, al, eps*l, c1, c2, mu_ok, mu[0] if mu_ok else None))
for (pi, si, k, l, be, al, eps, cT, cU) in both:
    g = k - al; h = l - abs(be); holds = norm(pi)**(2*k - 2*g) <= 7 * norm(si)**h
    ok &= holds
    print('  BOTH: pi=%s sigma=%s k=%d l=%d beta=%d S2=(%d,%d) cT=%s cU=%s: N(pi)^(2k-2g) <= 7 N(sigma)^h: %s' % (pi, si, k, l, be, al, eps*l, cT, cU, holds))
print('# matches' if ok else '# DIFFERS')
