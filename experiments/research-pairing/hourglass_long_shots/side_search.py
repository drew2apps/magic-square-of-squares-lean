"""Written by an AI model, not read by a person.

Exact search for the side families, uniform in the second prime q and in its exponent L (an experiment, not a
proof).  A side family (K, AL, e1, e3) has a solution with first prime p exactly when, for X a Gaussian prime
above p,
    U(X) = e1 X^{4K} + Xbar^{4K} + e3 X^{2(K+AL)} Xbar^{2(K-AL)}  =  mu * unit * Y^{4L}
for a rational integer mu, a Gaussian prime Y above some prime q = 1 (mod 4) and some L >= 1.  U depends only on
(K, AL, e1, e3, X), so one evaluation tests every q and every L: the primitive part of U must have norm q^{4L}.
(U(Xbar) = +-conj U(X) and U(iX) = U(X), so one X per prime p suffices.)

Part 1: every family with K <= K1 and every prime p = 1 (mod 4), p <= P1.
Part 2: the four families left open for k, l <= 6 after Theorem C, (5, 4, +1, +-1) and (6, 5, +1, +-1), and every
        prime p = 1 (mod 4), p <= P2.  Also recorded: the content of U is 1 or 3 in every case (Lemma T), and
        content 3 occurs exactly when e3 = eps^g, eps = Re(X^4) mod 3.
Part 3: Lemma Q (mu is a fourth power modulo p) rests on U = Xbar^{4K} (mod X^{2(K+AL)}); checked exactly.

Run from the repository root (about 20 s):
    python3 -I experiments/research-pairing/hourglass_long_shots/side_search.py
"""
import sys
from math import gcd, isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lslib as L  # noqa: E402

K1, P1 = 12, 100000
P2 = 10000000
ok = True
print("Written by an AI model, not read by a person.  Output of side_search.py")


def gaussian_primes(bound):
    """All (p, (m, n)) with p = m^2 + n^2 <= bound prime, m > n > 0, sorted by p."""
    sieve = bytearray([1]) * (bound + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(bound) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(range(i * i, bound + 1, i)))
    out = []
    for m in range(2, isqrt(bound) + 1):
        for n in range(1, m):
            p = m * m + n * n
            if p > bound:
                break
            if p % 2 and sieve[p]:
                out.append((p, (m, n)))
    out.sort()
    return out


def test_family_set(fams, gps):
    """fams: list of (K, AL, e1, e3).  Returns (cases, hits, content histogram)."""
    Kmax = max(f[0] for f in fams)
    cases = 0
    hits = []
    hist = {}
    for p, X in gps:
        X2 = L.gmul(X, X)
        Xb2 = L.gconj(X2)
        pw = [(1, 0)]
        for _ in range(2 * Kmax):
            pw.append(L.gmul(pw[-1], X2))
        pwb = [L.gconj(t) for t in pw]
        for (K, AL, e1, e3) in fams:
            a = pw[2 * K]
            b = pwb[2 * K]
            c = L.gmul(pw[K + AL], pwb[K - AL])
            U = (e1 * a[0] + b[0] + e3 * c[0], e1 * a[1] + b[1] + e3 * c[1])
            cases += 1
            cont = gcd(abs(U[0]), abs(U[1]))
            N = (U[0] // cont) ** 2 + (U[1] // cont) ** 2
            # cheap necessary conditions for N = q^{4L} with q = 1 (mod 4): N = 1 (mod 16), and a fourth power mod 5, 13
            if N % 16 == 1 and pow(N, 3, 13) in (0, 1) and N % 5 in (0, 1):
                r = L.iroot(N, 4)
                if r > 1 and r ** 4 == N:
                    pp = L.prime_power(r)
                    if pp is not None and pp[0] % 4 == 1:
                        hits.append((K, AL, e1, e3, p, cont, pp))
            hist[(e1, cont if cont <= 3 else "other")] = hist.get((e1, cont if cont <= 3 else "other"), 0) + 1
    return cases, hits, hist


# ---- Part 1 ----
fams = [(K, AL, e1, e3) for K in range(2, K1 + 1) for AL in range(1, K) for e1 in (1, -1) for e3 in (1, -1)]
gps = gaussian_primes(P1)
cases, hits, hist = test_family_set(fams, gps)
print("Part 1: %d families (K <= %d), %d primes p = 1 (mod 4) up to %d: %d cases, %d with U = mu * unit * Y^{4L}"
      % (len(fams), K1, len(gps), P1, cases, len(hits)))
for h in hits:
    print("   HIT (K, AL, e1, e3, p, content, (q, L)):", h)
ok = ok and not hits

# ---- Part 2 ----
fams2 = [(5, 4, 1, 1), (5, 4, 1, -1), (6, 5, 1, 1), (6, 5, 1, -1)]
gps2 = gaussian_primes(P2)
cases2, hits2, hist2 = test_family_set(fams2, gps2)
print("Part 2: families %s, %d primes p = 1 (mod 4) up to %d: %d cases, %d with U = mu * unit * Y^{4L}"
      % (fams2, len(gps2), P2, cases2, len(hits2)))
for h in hits2:
    print("   HIT:", h)
print("   contents of U seen (e1, content): %s" % sorted(hist2.items(), key=str))
ok = ok and not hits2 and set(k[1] for k in hist2) <= {1, 3}
# content 3 exactly when e3 = eps^g (g = 1 here: e3 = eps), eps = Re(X^4) mod 3
bad = 0
n3 = 0
for p, X in gps2[:20000]:
    x1 = L.gpow(X, 4)[0]
    eps = 1 if x1 % 3 == 1 else -1
    for (K, AL, e1, e3) in fams2:
        U = L.U_value(K, AL, e1, e3, X)
        cont = gcd(abs(U[0]), abs(U[1]))
        n3 += cont == 3
        if (cont == 3) != (e3 == eps ** (K - AL)):
            bad += 1
print("   content 3 exactly when e3 = eps^g: %d cases (content 3 in %d), failures %d" % (4 * 20000, n3, bad))
ok = ok and bad == 0

# ---- Part 3 ----
bad = 0
cnt = 0
for p, X in gps[:300]:
    for (K, AL, e1, e3) in fams[::7]:
        U = L.U_value(K, AL, e1, e3, X)
        Xb4K = L.gpow(L.gconj(X), 4 * K)
        diff = (U[0] - Xb4K[0], U[1] - Xb4K[1])
        mod = L.gpow(X, 2 * (K + AL))
        t = L.gmul(diff, L.gconj(mod))
        nn = L.gnorm(mod)
        cnt += 1
        if t[0] % nn or t[1] % nn:
            bad += 1
print("Part 3: U = Xbar^{4K} (mod X^{2(K+AL)}): %d cases, failures %d" % (cnt, bad))
ok = ok and bad == 0
print("# matches" if ok else "# DIFFERS")
