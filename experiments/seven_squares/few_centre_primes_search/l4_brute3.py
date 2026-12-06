"""L4-3: an independent brute force for the three-prime search. Written by an AI model; not read by a person.
Experiment, not counted; nothing here changes the census.

1. Every centre root e <= N whose part prime to 2 and to the primes = 3 (mod 4) has exactly three distinct primes
   = 1 (mod 4) (e = g p^a q^b r^c): the deviations found by enumerating s (2 e^2 = s^2 + t^2, x = (t^2 - s^2)/2),
   with no parametrisation, are compared with g^2 D(p^a q^b r^c) from l4_exact.dev_set (Lemmas 1 and 2 of
   NOTES_L4.md), and are searched for seven-square relations (x1 + x2 = x3, three distinct |x|) and nine-square ones
   (x1 + x2 and x1 - x2 both deviations, four distinct |x|).
2. Checksums: for the centres p^a q^b r^c of `l4_three three R A B C 0 1` (p < q < r < R) the sum of x^2 over the
   enumerated deviations, mod 2^61 - 1, to compare with that run's SUMMARY checksum.
3. The CASEA flags of `l4_three threep R A B C 0 1`, recomputed with exact integers (the eight deviations prime to
   p, q, r, and the pairs whose sum is divisible by p, q and r), printed as a count and a SHA-256 of the sorted list.
4. The case analysis of the pruned mode, at the level of indices (no arithmetic): for exponents (a, b, c) with
   a, b, c <= 2, every triple of indices (i1, i2, i3) in pairwise distinct classes in which each prime divides at most
   one of the three deviations (x(k) is divisible by p_j iff 0 < k_j < 2 a_j) is matched, in some order, by one of the
   loops of l4_three.c: pattern A (two corners, the third divisible by all three primes: then the CASEA congruences
   hold), pattern B(t) (a corner, a value of S[t] = prime to the two primes other than t, and a value prime to t),
   or pattern C (one value of each S[t]). Exact relations are of this form after the reduction of Lemma 3.
usage: l4_brute3.py [--write]   (prints; with --write, writes l4_brute3.txt; without, compares with it)"""
import sys, os, math, hashlib, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l4_exact
import l4_check3

N = 40000
CHECKSUM_RUNS = [(60, 1, 1, 1), (30, 2, 2, 1), (20, 2, 2, 2)]
FLAG_RUNS = [(300, 3, 3, 3), (2000, 1, 1, 1)]
M = (1 << 61) - 1
HEAD = 'L4-3 brute force. Written by an AI model; not read by a person. Experiment, not counted.'


def factor(n):
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1; n //= d
        d += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f


def enumerate_devs(e):
    """The signed nonzero deviations of centre root e, by enumerating s."""
    out = set(); E2 = 2 * e * e
    for s in range(0, math.isqrt(e * e) + 1):
        t2 = E2 - s * s; t = math.isqrt(t2)
        if t * t == t2 and t > s:
            x = (t2 - s * s) // 2
            out.add(x); out.add(-x)
    return out


def has_relations(Dset):
    seven = nine = 0
    L = sorted(Dset)
    for x in L:
        for y in L:
            z = x + y
            if z in Dset and len({abs(x), abs(y), abs(z)}) == 3:
                seven += 1
                if x - y in Dset and len({abs(x), abs(y), abs(z), abs(x - y)}) == 4: nine += 1
    return seven, nine


def primes1(R):
    return [p for p in range(5, R, 4) if all(p % d for d in range(2, math.isqrt(p) + 1))]


def main():
    out = [HEAD]
    # 1
    count = 0; bad = 0; rel = [0, 0]; cores = set()
    for e in range(1, N + 1):
        f = factor(e)
        split = sorted((p, a) for p, a in f.items() if p % 4 == 1)
        if len(split) != 3: continue
        g = e
        for p, a in split: g //= p ** a
        enum = enumerate_devs(e)
        _, D = l4_exact.dev_set(split)
        if enum != {g * g * x for x in D.values()}: bad += 1
        s7, s9 = has_relations(enum)
        rel[0] += s7; rel[1] += s9; count += 1; cores.add(tuple(split))
    out.append('part 1: centre roots e <= %d with exactly three primes = 1 (mod 4): %d (%d distinct cores p^a q^b r^c)' % (N, count, len(cores)))
    out.append('  enumerated deviation set != g^2 D(core): %d' % bad)
    out.append('  seven-square relations in the enumerated sets: %d; nine-square: %d' % tuple(rel))
    # 2
    for R, A, B, C in CHECKSUM_RUNS:
        P = primes1(R); chk = 0; n = 0
        for p, q, r in itertools.combinations(P, 3):
            for a in range(1, A + 1):
                for b in range(1, B + 1):
                    for c in range(1, C + 1):
                        e = p ** a * q ** b * r ** c
                        for x in enumerate_devs(e): chk = (chk + x * x) % M
                        n += 1
        out.append('part 2: l4_three three %d %d %d %d 0 1: centres %d, checksum by enumeration %d' % (R, A, B, C, n, chk))
    # 3
    for R, A, B, C in FLAG_RUNS:
        P = primes1(R); flags = []
        for p, q, r in itertools.combinations(P, 3):
            for a in range(1, A + 1):
                for b in range(1, B + 1):
                    for c in range(1, C + 1):
                        fac = [(p, a), (q, b), (r, c)]
                        _, Co = l4_check3.corner_values(fac)
                        if any(j != l4_exact.mirror(fac, i) and all((Co[i] + Co[j]) % m == 0 for m in (p, q, r))
                               for i in Co for j in Co):
                            flags.append('p=%d q=%d r=%d a=%d b=%d c=%d' % (p, q, r, a, b, c))
        h = hashlib.sha256('\n'.join(sorted(flags)).encode()).hexdigest()
        out.append('part 3: l4_three threep %d %d %d %d 0 1: CASEA flags %d, sha256 of the sorted list %s' % (R, A, B, C, len(flags), h))
    # 4
    tot = unc = 0
    for A3 in itertools.product((1, 2), repeat=3):
        W = [2 * a + 1 for a in A3]
        idxs = [k for k in itertools.product(*[range(w) for w in W]) if k != A3]
        mir = lambda k: tuple(2 * a - x for a, x in zip(A3, k))
        cl = lambda k: min(k, mir(k))
        div = lambda k: frozenset(j for j in range(3) if 0 < k[j] < 2 * A3[j])
        corner = lambda k: not div(k)
        inS = lambda k, t: all(j == t or not (0 < k[j] < 2 * A3[j]) for j in range(3))
        primeto = lambda k, t: not (0 < k[t] < 2 * A3[t])
        for i1 in idxs:
            for i2 in idxs:
                for i3 in idxs:
                    if len({cl(i1), cl(i2), cl(i3)}) < 3: continue
                    d = [div(i1), div(i2), div(i3)]
                    if any(len([1 for x in d if j in x]) > 1 for j in range(3)): continue
                    tot += 1; ok = False
                    for y1, y2, y3 in itertools.permutations((i1, i2, i3)):
                        if corner(y2) and corner(y3) and div(y1) == frozenset((0, 1, 2)): ok = True
                        if any(corner(y3) and inS(y2, t) and primeto(y1, t) for t in range(3)): ok = True
                        if inS(y1, 0) and inS(y2, 1) and inS(y3, 2): ok = True
                    if not ok: unc += 1
    out.append('part 4: index triples with each prime dividing at most one deviation (a, b, c <= 2): %d; not matched by a loop: %d' % (tot, unc))
    text = '\n'.join(out) + '\n'
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'l4_brute3.txt')
    sys.stdout.write(text)
    if '--write' in sys.argv:
        open(here, 'w').write(text)
    else:
        print('# matches' if os.path.exists(here) and open(here).read() == text else '# DIFFERS')


if __name__ == '__main__':
    main()
