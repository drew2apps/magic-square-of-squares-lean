"""L9 (round 18): the bad primes, and 7, at which tau+ = (2,1,1,7) and tau- = (2,1,14,2) fail. Written by an AI model,
not read by a person. Experiment (tier D), not counted; nothing here changes the census.

Ratios: coprime m/n, 1 <= n < m <= B, 4 | m, 25 | m^2 + n^2, non-degenerate (l6_exact.degenerate), in the order of
l9_good.c; part PART of NPARTS is the same slice as there.  For each ratio the primes tested are 7 and every bad prime
(z16_five.bad_primes: 2, 3, the primes of m n (m^2 - n^2)(m^2 + n^2) and of the octic m^8 + 14 m^4 n^4 + n^8, the
octic factored by PARI and each factor checked prime by PARI isprime), each by the repository's exact local test
(g1/exact_local.allowed_at via z16_five; at 2 its test of depth 12), as in l6_exact.py step 4.  (7 is tested whether
it is bad or good for the ratio: it is in the support of both tuples.)
Output: "R m n q1,q2,..." (the bad primes; 7 marked 7g when good for the ratio), "F m n T q" for each failure
(T = + or -), then a COUNTS line with, as a check, the number of ratios where the test at 7 fails although
l6_exact.support_ok holds, or passes although it fails (expected 0 on the data seen).
usage (repository root): python3 -I experiments/local_laws_and_pairings/tau_failure_atlas/l9_bad.py B PART NPARTS"""
import sys
from math import gcd
from pathlib import Path
REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / 'experiments' / 'local_laws_and_pairings' / 'tau_els_sieve'))
import l6_exact as E
Z, X = E.Z, E.X
TAUS = (('+', (2, 1, 1, 7)), ('-', (2, 1, 14, 2)))


def ratios(B):
    """25 | m^2 + n^2 with gcd(m, n) = 1 means 5 does not divide m and n = +-7m (mod 25), as 7^2 = -1 (mod 25)."""
    for m in range(4, B + 1, 4):
        if m % 5 == 0: continue
        for n in sorted(r + k for r in {7 * m % 25, -7 * m % 25} for k in range(0, m, 25) if 0 < r + k < m):
            if gcd(m, n) != 1 or E.degenerate(m, n): continue
            assert (m * m + n * n) % 25 == 0
            yield m, n


def main():
    B, part, np_ = (int(x) for x in sys.argv[1:4])
    R = list(ratios(B)); lo, hi = len(R) * part // np_, len(R) * (part + 1) // np_
    nf = {'+': 0, '-': 0}; mism7 = 0
    for m, n in R[lo:hi]:
        forms = Z.TD.magic(m, n)[0]; bp = sorted(Z.bad_primes(m, n))
        qs = sorted(set(bp) | {7})
        print('R %d %d %s' % (m, n, ','.join(str(q) if q in bp else '%dg' % q for q in qs)))
        for q in qs:
            L, al = X.allowed_at(forms, q)
            for T, tau in TAUS:
                ok = tuple(L.dlabel(d) for d in tau) in al
                if not ok: nf[T] += 1; print('F %d %d %s %d' % (m, n, T, q))
                if q == 7 and ok != E.support_ok(tau, m, n): mism7 += 1
    print('COUNTS B=%d ratios_all=%d part_ratios=%d fail_plus=%d fail_minus=%d test7_vs_support_mismatch=%d'
          % (B, len(R), hi - lo, nf['+'], nf['-'], mism7))
    return 0


if __name__ == '__main__':
    sys.exit(main())
