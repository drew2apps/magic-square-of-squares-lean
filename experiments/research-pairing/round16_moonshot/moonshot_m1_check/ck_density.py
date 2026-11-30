"""Written by an AI model, not read by a person.

ck_density.py: the reviewer's own local densities of tau+ = (2,1,1,7) and tau5+ = (2,1,1,7;2) at every prime
11 <= p <= 3000, against the numbers printed in moonshot_m1_local/m1_density.txt (density model M1-D).

For each prime p and each residue t = m/n in P^1(F_p) one ratio with that residue is tested with the exact local test
of ck_lib (good residues: (t, 1); bad residues: a lift at which the bad factor has valuation 1).  f4(p), f5(p) = share
of the p + 1 residues at which the four-class / five-class tuple is locally soluble.
Compared: f4, f5 at the 12 primes printed in m1_density.txt part 2; the products over the 187 primes 11..1153
(1.5515e-14 and 1.1384e-27 there); "five-class table inside the four-class table"; the tail (1153, 3000]: product of
the densities at good residues, to be set against the sampled factors 0.60 (four) and 1.0e-05 (five) that M1-D uses
for the good primes in (1153, 40000), and the largest prime with a failing good residue (M1-D: four classes "last
failure at 1181" in its sample).
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m1_check/ck_density.py   (about 10 min)
"""
import sys, pathlib
from math import gcd
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ck_lib as L

T5 = (2, 1, 1, 7, 2)
F4 = (0, 1, 2, 3)
PAPER = {11: (1.0000, 1.0000), 13: (0.2857, 0.2857), 17: (0.3333, 0.3333), 29: (0.3333, 0.1667), 41: (0.3333, 0.3333),
         61: (0.2903, 0.1935), 101: (0.3333, 0.2353), 197: (0.6970, 0.3485), 397: (0.6784, 0.4422), 601: (0.9601, 0.7475),
         997: (0.8958, 0.7134), 1153: (0.9896, 0.8752)}


def Q1(m, n):
    return m**4 - 2*m**3*n + 2*m*m*n*n + 2*m*n**3 + n**4


def Q2(m, n):
    return Q1(m, n) + 4*m*n*(m*m - n*n)


def lift(t, p):
    """(m, n, is_bad): a coprime pair with m/n = t modulo p (t = p means infinity); bad factors get valuation 1."""
    if t == p:
        return 1, p, True
    for j in range(0, 6):
        m = t + p*j; n = 1
        if m == 0:
            continue
        vals = [m, m - n, m + n, m*m + n*n, Q1(m, n), Q2(m, n)]
        v = [L.vp(x, p) for x in vals if x != 0]
        if len(v) < 6:
            continue
        if max(v) <= 1:
            return m, n, max(v) == 1
    raise ArithmeticError('no lift')


ok = True
PR = [p for p in L.primes_upto(3000) if p >= 11]
prod4 = 1.0; prod5 = 1.0; inside = True; rows = []
tail4 = 1.0; tail5 = 1.0; last4 = None; last5 = None; tailfail4 = 0; tailfail5 = 0; tailres = 0
tail4_14 = 1.0; tail5_14 = 1.0
inert_fail_last4 = None; inert_fail_last5 = None
for p in PR:
    n4 = 0; n5 = 0; g = 0; g4 = 0; g5 = 0
    for t in range(p + 1):
        m, n, bad = lift(t, p)
        s5 = L.soluble(m, n, T5, p)
        s4 = True if s5 else L.soluble(m, n, T5, p, F4)
        n4 += s4; n5 += s5
        if not bad:
            g += 1; g4 += s4; g5 += s5
    f4 = n4/(p + 1); f5 = n5/(p + 1)
    if p <= 1153:
        prod4 *= f4; prod5 *= f5
        if p in PAPER:
            rows.append((p, f4, f5))
    else:
        tail4 *= g4/g; tail5 *= g5/g
        if p % 4 == 1:
            tail4_14 *= g4/g; tail5_14 *= g5/g
        tailres += g; tailfail4 += g - g4; tailfail5 += g - g5
    if g4 < g:
        last4 = p
        if p % 4 == 3:
            inert_fail_last4 = p
    if g5 < g:
        last5 = p
        if p % 4 == 3:
            inert_fail_last5 = p
print('Part 1: the 12 primes printed in m1_density.txt part 2 (f4, f5 over the p + 1 residues)')
for (p, f4, f5) in rows:
    a = abs(f4 - PAPER[p][0]) < 6e-5 and abs(f5 - PAPER[p][1]) < 6e-5
    print('  p = %4d: reviewer %.4f %.4f   m1_density.txt %.4f %.4f   equal to 4 decimals: %s' % (p, f4, f5, PAPER[p][0], PAPER[p][1], a))
    if not a:
        ok = False
print('Part 2: products over the 187 primes 11 <= p <= 1153')
print('  four classes: reviewer %.4e, m1_density.txt 1.5515e-14;  five classes: reviewer %.4e, m1_density.txt 1.1384e-27' % (prod4, prod5))
if abs(prod4/1.5515e-14 - 1) > 2e-4 or abs(prod5/1.1384e-27 - 1) > 2e-4:
    ok = False
print('Part 3: the tail 1153 < p <= 3000, good residues only (%d residues at %d primes)' % (tailres, sum(1 for p in PR if p > 1153)))
print('  failing good residues: four classes %d, five classes %d' % (tailfail4, tailfail5))
print('  product of the pass densities at good residues: four classes %.4f, five classes %.4e (primes = 1 mod 4 alone: %.4f, %.4e)' % (tail4, tail5, tail4_14, tail5_14))
print('  largest prime <= 3000 with a failing good residue: four classes %s, five classes %s; largest such prime = 3 (mod 4): four %s, five %s' % (last4, last5, inert_fail_last4, inert_fail_last5))
print('  M1-D uses for ALL good primes in (1153, 40000) the sampled factors 0.60 (four) and 1.0e-05 (five), with "last failure at 1181" (four)')
print('# matches' if ok else '# DIFFERS')
