"""Written by an AI model, not read by a person.

Exact search, independent of the proofs, for seven-square configurations with centre root e = p^k q^l for the
exponent pairs that SEVEN_TWO_PRIMES.md claims to be impossible: all solutions of x1 + x2 = x3 among the numbers
x = |Im(pi^{2(k+a)} pibar^{2(k-a)} sigma^{2(l+b)} sigmabar^{2(l-b)})|, (a, b) != 0 in the box modulo sign
(so every support and every sign pattern, primitive or not, x1 = x2 allowed).  Ordered pairs (p, q), p != q.

Run from the repository root (about 45 s):
    python3 -I experiments/research-pairing/seven_two_primes/small_search.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "sunit_r2"))
import s7lib as L  # noqa: E402
from s2lib import x_table  # noqa: E402

ok = True
for (k, l, bound) in ((2, 1, 30000), (3, 1, 10000), (2, 2, 10000), (3, 2, 5000)):
    ps = L.primes_1mod4(bound)
    gps = [L.gauss_prime(p) for p in ps]
    pairs = hits = 0
    for i in range(len(ps)):
        for j in range(len(ps)):
            if i == j:
                continue
            vals = sorted(abs(v) for v in x_table(gps[i], gps[j], k, l).values())
            st = set(vals)
            pairs += 1
            n = len(vals)
            for a in range(n):
                for b in range(a, n):
                    if vals[a] + vals[b] in st:
                        hits += 1
    if hits:
        ok = False
    print("e = p^%d q^%d: %d primes = 1 (mod 4) below %d, %d ordered pairs (p, q), %d values x per pair; "
          "solutions x1 + x2 = x3: %d" % (k, l, len(ps), bound, pairs, n, hits))
    sys.stdout.flush()
print("# matches" if ok else "# DIFFERS")
