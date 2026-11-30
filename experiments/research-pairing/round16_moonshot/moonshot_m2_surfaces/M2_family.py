"""Written by an AI model, not read by a person.

M2_family.py: the cleanest family "congruence plus factorisation shape" on the Frey route, counted to m = 30000
and checked against PARI.  Run from the repository root:

    python3 -I experiments/research-pairing/moonshot_m2_surfaces/M2_family.py > .../M2_family.txt

Pairs (r, s), r > s > 0 coprime of opposite parity, with m = max(r^2 - s^2, 2rs) <= 30000 (5,356 ratios).
a = r^2 - 2rs - s^2, b = r^2 + 2rs - s^2, k = r^2 + s^2; a* = a, b* = b if r is odd and a* = -a, b* = -b if r is
even (then a* = b* = 1 mod 8: the normalisation of exceptional_family/EXCEPTIONAL_FAMILY.md, section 1).
Family Phi (XF-4, case 1, for (alpha, beta) = (a, b) or (b, a)):
    |alpha| is prime, k is prime, every prime of beta is 7 mod 8, and alpha* = 9 mod 16.
Claim tested: on Phi the curve E(alpha, beta): y^2 = x (x + beta^2)(x - alpha^2) has rank 0 (PARI ellrank upper
bound 0) and root number +1.
S1 (XF-5): no prime = +-1 mod 8 divides r s (r^2 - s^2).
Needs cypari2.  Deterministic.  About 1 minute.
"""
import sys
from pathlib import Path
from math import gcd
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from M2_lib import pari  # noqa: E402


def primes(n):
    n = abs(n)
    if n <= 1:
        return []
    return [int(p) for p in pari.factor(n)[0]]


tot = 0; phi = 0; phi_rank0 = 0; phi_w = 0; phi_s1 = 0; both = 0; sym_bad = 0; shape = 0; shape_wminus = 0
examples = []
for r in range(2, 191):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0:
            continue
        m, n = max(r * r - s * s, 2 * r * s), min(r * r - s * s, 2 * r * s)
        if m > 30000:
            continue
        tot += 1
        a = r * r - 2 * r * s - s * s; b = r * r + 2 * r * s - s * s; k = r * r + s * s
        sg = 1 if r % 2 else -1
        s1 = not any(p % 8 in (1, 7) for p in primes(r * s * (r * r - s * s)))
        hit = 0
        for al, be in ((a, b), (b, a)):
            if not (pari.isprime(abs(al)) and pari.isprime(k) and all(p % 8 == 7 for p in primes(be))):
                continue
            shape += 1
            E = pari.ellinit([0, be * be - al * al, 0, -al * al * be * be, 0])
            w = int(pari.ellrootno(E))
            # XF-2: (k/|alpha|) = -1 iff alpha* = 9 mod 16
            if (int(pari.kronecker(k, abs(al))) == -1) != ((sg * al) % 16 == 9):
                sym_bad += 1
            if w != 1:
                ok_w = False; shape_wminus += 1
            if (sg * al) % 16 != 9:
                continue
            hit += 1
            rk = pari.ellrank(E)
            phi_rank0 += int(rk[1]) == 0
            phi_w += w == 1
        if hit:
            phi += 1; both += hit == 2
            if s1:
                phi_s1 += 1
                if len(examples) < 12:
                    examples.append((m, n))
print('# square-type ratios with m <= 30000: %d' % tot)
print('# curves of the prime shape (|alpha|, k prime, primes of beta all 7 mod 8): %d; root number -1 among them: %d' % (shape, shape_wminus))
print('# XF-2 symbol check (k/|alpha|) = -1 iff alpha* = 9 mod 16: failures %d' % sym_bad)
print('# ratios in Phi: %d (both curves in Phi: %d); curves in Phi with PARI upper bound 0: %d; with root number +1: %d' % (phi, both, phi_rank0, phi_w))
print('# ratios in Phi and S1: %d; first: %s' % (phi_s1, examples))
ok = (tot == 5356) and sym_bad == 0 and shape_wminus == 0
print('# matches' if ok else '# DIFFERS')
