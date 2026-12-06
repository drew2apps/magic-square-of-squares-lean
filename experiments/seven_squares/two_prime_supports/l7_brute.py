"""L7 (round 16): an independent brute force for l7_find.c. Written by an AI model; not read by a person. Experiment
(tier D), not counted; nothing here changes the census.

For every prime r = 1 (mod 4) below R (sympy), sigma = c + d i with N(sigma) = r (found by search over c), it computes
the real and imaginary parts of sigma^2, sigma^4 (DEG = 2) and also sigma^6, sigma^8 (DEG = 4) as Python integers,
factors each whole with sympy.factorint (not the factor split that l7_find uses), and lists every prime t = 1 (mod 4),
t != r, 2 t^3 > r, with t^2 dividing one of them. It compares the set of pairs (t, r) with the "C" lines of the given
l7_find output (same DEG, same R) and prints both counts, their SHA-256 and whether they agree.
usage (repository root): python3 -I experiments/seven_squares/two_prime_supports/l7_brute.py DEG R L7_FIND_OUTPUT"""
import sys, hashlib
from math import isqrt
from sympy import primerange, factorint


def pairs(DEG, R):
    out = set()
    for r in primerange(5, R):
        if r % 4 != 1: continue
        c = next(c for c in range(1, isqrt(r) + 1) if isqrt(r - c * c) ** 2 == r - c * c)
        d = isqrt(r - c * c); x = (c, d); pw = (1, 0)
        for n in range(1, 2 * DEG + 1):
            pw = (pw[0] * x[0] - pw[1] * x[1], pw[0] * x[1] + pw[1] * x[0])
            if n % 2: continue
            for v in pw:
                if v == 0: continue
                for t, e in factorint(abs(v)).items():
                    if e >= 2 and t % 4 == 1 and t != r and 2 * t ** 3 > r: out.add((t, r))
    return out


def main():
    DEG, R, F = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    b = pairs(DEG, R)
    f = set()
    for line in open(F):
        w = line.split()
        if w and w[0] == 'C': f.add((int(w[1]), int(w[2])))
    h = lambda s: hashlib.sha256(' '.join('%d,%d' % p for p in sorted(s)).encode()).hexdigest()[:16]
    print('L7 brute force DEG=%d R=%d. Written by an AI model; not read by a person. Experiment, not counted.' % (DEG, R))
    print('brute force: %d pairs (t, r), sha256 %s; l7_find: %d pairs, sha256 %s; %s' % (
        len(b), h(b), len(f), h(f), 'AGREE' if b == f else 'DISAGREE: only brute %s, only finder %s' % (sorted(b - f)[:10], sorted(f - b)[:10])))
    return 0 if b == f else 1


if __name__ == '__main__':
    sys.exit(main())
