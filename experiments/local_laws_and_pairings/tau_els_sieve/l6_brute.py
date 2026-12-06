"""L6: an independent brute force for l6_sieve.c on a small range. Written by an AI model; not read by a person.
Experiment, not counted; nothing here changes the census.

For every pair 1 <= n < m <= H (not both even, not both divisible by 3) and every prime p of the table that keeps
fewer than p + 1 classes, the class m/n mod p (p when n = 0 mod p; a pair with p | m and p | n is kept there) is looked
up directly, with no wheel and no lattice; a survivor must also have gcd(m, n) = 1. Prints the number of pairs tested, the number of survivors and a SHA-256 of
the sorted survivor list, to compare with `l6_sieve TABLE H 0 1 NW` for several NW.
usage (repository root): python3 -I experiments/local_laws_and_pairings/tau_els_sieve/l6_brute.py TABLE H"""
import sys, hashlib
from math import gcd


def main():
    T = {}
    for l in open(sys.argv[1]):
        if l[0] == '#': continue
        w = [int(x) for x in l.split()]
        if w[1] < w[0] + 1: T[w[0]] = set(w[2:])
    H = int(sys.argv[2]); ps = sorted(T)
    inv = {p: [0] + [pow(b, -1, p) for b in range(1, p)] for p in ps}
    surv = []; tested = 0
    for m in range(2, H + 1):
        for n in range(1, m):
            if (m % 2 == 0 and n % 2 == 0) or (m % 3 == 0 and n % 3 == 0): continue
            tested += 1
            for p in ps:
                a, b = m % p, n % p
                if b == 0:
                    if a == 0: continue
                    c = p
                else: c = a * inv[p][b] % p
                if c not in T[p]: break
            else:
                if gcd(m, n) == 1: surv.append((m, n))
    h = hashlib.sha256(''.join('%d %d\n' % s for s in sorted(surv)).encode()).hexdigest()
    print('H=%d pairs tested %d survivors %d sha256 %s' % (H, tested, len(surv), h))


if __name__ == '__main__':
    main()
