"""L6 (round 16): the congruence classes mod 2^6 and 5^3 of the sieve survivors that pass every good prime and are
then excluded at a bad prime. Written by an AI model; not read by a person. Experiment (tier D), not counted; nothing
here changes the census.
For each "S m n" line of the files: the steps of l6_exact.py for the tuple TAU (coprime, support, good primes
1153 < p < 67,583), and for those left, the first bad prime that excludes TAU (or none). For each excluded pair it
prints m, n, the excluding prime, (m mod 64, n mod 64), the projective class m/n mod 64 or n/m mod 64 (one of m, n is
odd), (m mod 125, n mod 125), m/n mod 125 (or 'n=0' / 'inf' forms), m^2 + n^2 mod 64 and mod 125, and the 2- and
5-adic valuations of m, n, m - n, m + n, m^2 + n^2. Then tallies.
Mode --local L: for every projective class r of P^1(Z/64) and of P^1(Z/125) (r = m/n, or n/m when p | n), L coprime
lifts (m, n) with 1 <= n < m < 10^9 (fixed seed), non-degenerate, and the repository's exact local test at 2 (resp. 5)
for the tuple: whether the class always passes, never passes, or both happen. This tests whether the test at 2 and at
5 is a condition on the class mod 2^6, 5^3 (a sample of lifts, not a proof: the 2/5 class rule is SAMPLED, not proved).
Exit status 1 if a class gave both outcomes or the passing classes differ from the rule (added on integration, run 15,
after review z36).
usage (repository root): python3 -I experiments/local_laws_and_pairings/tau_els_sieve/l6_classes.py TAU FILE...
                         python3 -I experiments/local_laws_and_pairings/tau_els_sieve/l6_classes.py TAU --local L [N2 N5]   (moduli; default 64 125)"""
import sys
from math import gcd
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import l6_exact as E


def v(x, p):
    if x == 0: return 99
    k = 0
    while x % p == 0: x //= p; k += 1
    return k


def proj(m, n, N, p):
    if n % p: return 'm/n=%d' % (m * pow(n, -1, N) % N)
    return 'n/m=%d' % (n * pow(m, -1, N) % N)


def local(tau, L, N2=64, N5=125):
    import random
    rnd = random.Random(20261128)
    bad = 0
    for p, N in ((2, N2), (5, N5)):
        classes = [('m/n', r) for r in range(N)] + [('n/m', r) for r in range(0, N, p)]
        out = {}
        for kind, r in classes:
            res = set(); got = 0
            while got < L:
                if kind == 'm/n':
                    n = rnd.randrange(1, 10 ** 9)
                    if n % p == 0: continue
                    m = (r * n) % N + N * rnd.randrange(0, 10 ** 9 // N)
                else:
                    m = rnd.randrange(1, 10 ** 9)
                    if m % p == 0: continue
                    n = (r * m) % N + N * rnd.randrange(0, 10 ** 9 // N)
                if m <= n:
                    m, n = n, m
                    if (kind == 'm/n' and n % p == 0) or (kind == 'n/m' and m % p == 0): continue
                    # the swap changes the class: keep only lifts that stay in it
                    c = ('m/n', m * pow(n, -1, N) % N) if n % p else ('n/m', n * pow(m, -1, N) % N)
                    if c != (kind, r): continue
                if n < 1 or gcd(m, n) != 1 or E.degenerate(m, n): continue
                forms = E.Z.TD.magic(m, n)[0]
                Lb, al = E.X.allowed_at(forms, p)
                res.add(tuple(Lb.dlabel(d) for d in tau) in al); got += 1
            out[(kind, r)] = res
        always = sorted(c for c, v in out.items() if v == {True})
        never = sum(1 for v in out.values() if v == {False}); mixed = sorted(c for c, v in out.items() if len(v) == 2)
        rule = (all(k == 'm/n' and r % 4 == 0 for k, r in always) and len(always) == N // 4) if p == 2 else \
            (all(k == 'm/n' and r % 25 in (7, 18) for k, r in always) and len(always) == 2 * N // 25)
        print('tuple %s at %d, classes of P^1(Z/%d): %d, %d lifts each: always pass %d; never pass %d; both %d %s; '
              'the passing classes are exactly %s: %s' % (tau, p, N, len(classes), L, len(always), never, len(mixed), mixed,
              '4 | m' if p == 2 else 'm/n = 7 or 18 (mod 25)', rule))
        if mixed or not rule: bad += 1
    return 1 if bad else 0


def main():
    tau = tuple(int(x) for x in sys.argv[1].split(','))
    if sys.argv[2] == '--local': return local(tau, *[int(x) for x in sys.argv[3:]])
    pairs = sorted({tuple(int(x) for x in l.split()[1:3]) for f in sys.argv[2:] for l in open(f) if l.startswith('S ')})
    rows = []
    for m, n in pairs:
        if gcd(m, n) != 1 or not E.support_ok(tau, m, n): continue
        octic = m ** 8 + 14 * m ** 4 * n ** 4 + n ** 8
        if E.good_kill(tau, m, n, octic) is not None: continue
        forms = E.Z.TD.magic(m, n)[0]; killer = None
        for q in E.Z.bad_primes(m, n):
            L, al = E.X.allowed_at(forms, q)
            if tuple(L.dlabel(d) for d in tau) not in al: killer = q; break
        rows.append((m, n, killer, E.degenerate(m, n)))
    print('L6 classes, tuple %s. Written by an AI model; not read by a person. Experiment, not counted.' % (tau,))
    print('m n killer | m,n mod 64 | class mod 64 | m,n mod 125 | class mod 125 | m2+n2 mod 64, 125 | v2(m,n,m-n,m+n,m2+n2) v5(...)')
    for m, n, k, dg in rows:
        vals = (m, n, m - n, m + n, m * m + n * n)
        print('%d %d %s%s | %d,%d | %s | %d,%d | %s | %d,%d | %s %s' % (
            m, n, k, ' (degenerate)' if dg else '', m % 64, n % 64, proj(m, n, 64, 2), m % 125, n % 125,
            proj(m, n, 125, 5), (m * m + n * n) % 64, (m * m + n * n) % 125,
            ','.join(str(v(x, 2)) for x in vals), ','.join(str(v(x, 5)) for x in vals)))
    ex = [r for r in rows if r[2] is not None]
    print('excluded at a bad prime: %d; by prime: %s' % (len(ex), sorted(Counter(r[2] for r in ex).items())))
    for N, p in ((64, 2), (8, 2), (125, 5), (25, 5), (5, 5)):
        print('classes mod %d: %s' % (N, sorted(Counter(proj(m, n, N, p) for m, n, _, _ in ex).items())))
    print('m^2 + n^2 mod 64: %s' % sorted(Counter((m * m + n * n) % 64 for m, n, _, _ in ex).items()))
    print('m^2 + n^2 mod 125: %s' % sorted(Counter((m * m + n * n) % 125 for m, n, _, _ in ex).items()))
    print('parity (m mod 2, n mod 2): %s' % sorted(Counter((m % 2, n % 2) for m, n, _, _ in ex).items()))
    print('v5 of (m, n, m - n, m + n, m^2 + n^2): %s' % sorted(Counter(tuple(min(v(x, 5), 9) for x in (m, n, m - n, m + n, m * m + n * n)) for m, n, _, _ in ex).items()))
    print('v2 of (m, n, m - n, m + n): %s' % sorted(Counter(tuple(min(v(x, 2), 9) for x in (m, n, m - n, m + n)) for m, n, _, _ in ex).items()))
    return 0


if __name__ == '__main__':
    sys.exit(main())
