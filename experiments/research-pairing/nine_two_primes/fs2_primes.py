#!/usr/bin/env python3
# Written by an AI model (N9), not read by a person.
"""The primes p = 1 (mod 4) with p^2 | 2^n - 1 or p^2 | 2^n + 1 for some 1 <= n <= NMAX, with the largest exponent.

Used by Proposition FS2 of NINE_TWO_PRIMES.md: in pattern B at pi, p^(2g) | 2^n +- 1 with 1 <= n <= 2l.
Exact: 2^n +- 1 is split into the cyclotomic values Phi_d(2) (2^n - 1 = prod_{d | n} Phi_d(2),
2^n + 1 = prod_{d | 2n, d not | n} Phi_d(2)); each Phi_d(2), d <= 2*NMAX, is factored by PARI and every factor is
certified prime by isprime (PARI isprime flag 0: BPSW below 2^64, APRCL/ECPP above; a proof in PARI, no certificate
stored).
Output: for each such p, the list of (n, sign, v_p).  Ends with '# matches' against fs2_primes_<NMAX>.txt.
Usage: fs2_primes.py NMAX [--write]
"""
import sys, os, time
import cypari2
pari = cypari2.Pari()
pari.allocatemem(400 * 10**6)

def main(NMAX):
    fac = {}   # d -> {prime: exponent} for Phi_d(2)
    t0 = time.time()
    for d in range(1, 2 * NMAX + 1):
        if d % 2 == 1 and d > NMAX: continue      # odd d > NMAX never divides n or 2n with d not | n
        v = int(pari.polcyclo(d, 2))
        f = {}
        if v > 1:
            F = pari.factor(v)
            for i in range(int(pari.matsize(F)[0])):
                p, e = int(F[i, 0]), int(F[i, 1])
                assert pari.isprime(p), ('not proved prime', d, p)   # PARI isprime: a primality proof
                f[p] = e
        fac[d] = f
    out = {}
    for n in range(1, NMAX + 1):
        for sign, ds in (('-', [d for d in range(1, n + 1) if n % d == 0]),
                         ('+', [d for d in range(1, 2 * n + 1) if (2 * n) % d == 0 and n % d != 0])):
            tot = {}
            for d in ds:
                for p, e in fac[d].items(): tot[p] = tot.get(p, 0) + e
            N = 2**n - 1 if sign == '-' else 2**n + 1
            chk = 1
            for p, e in tot.items(): chk *= p**e
            assert chk == N, (n, sign)
            for p, e in tot.items():
                if p % 4 == 1 and e >= 2: out.setdefault(p, []).append((n, sign, e))
    lines = []
    for p in sorted(out):
        lines.append('p=%d ' % p + ' '.join('2^%d%s1:v=%d' % x for x in out[p]))
    for L in lines: print(L)
    print('# factored the needed Phi_d(2), d <= %d, in %.1fs' % (2 * NMAX, time.time() - t0), file=sys.stderr)
    return lines

if __name__ == '__main__':
    NMAX = int(sys.argv[1])
    lines = main(NMAX)
    ref = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fs2_primes_%d.txt' % NMAX)
    if '--write' in sys.argv:
        open(ref, 'w').write('\n'.join(lines) + '\n'); print('# wrote', ref)
    elif os.path.exists(ref):
        assert open(ref).read().split('\n')[:-1] == lines; print('# matches')
    else:
        print('# no reference file', ref)
