"""Written by an AI model, not read by a person.

ck_window.py: spot checks just above the three windows that Theorem M1-H (ii) uses for the good primes (the bounds
are Weil's theorem applied to curves of genus 49, 129, 769; a failure just above a window would mean a wrong genus or
a reducible cover).  Tuple tau5+ = (2,1,1,7;2) (five forms) and tau+ (four forms), exact local test of ck_lib.
 (a) p = 3 (mod 4): the first three such primes >= 9619, EVERY good residue m/n (five forms; the tuple plays no role
     at an inert prime: only the five norms matter).
 (b) p = 1 (mod 4), four forms: the first three such primes above 67,583, 300 random good residues each.
 (c) p = 1 (mod 4), five forms: the first two such primes above 2,370,560, 40 random good residues each.
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m1_check/ck_window.py   (about 3 min)
"""
import sys, pathlib, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ck_lib as L
from sympy import nextprime

random.seed(1622)
T5 = (2, 1, 1, 7, 2)
F4 = (0, 1, 2, 3)
ok = True


def Q1(m, n):
    return m**4 - 2*m**3*n + 2*m*m*n*n + 2*m*n**3 + n**4


def Q2(m, n):
    return Q1(m, n) + 4*m*n*(m*m - n*n)


def good(t, p):
    return (t*(t**4 - 1)*Q1(t, 1)*Q2(t, 1)) % p != 0


def primes_from(start, r, count):
    out = []; p = start - 1
    while len(out) < count:
        p = int(nextprime(p))
        if p % 4 == r:
            out.append(p)
    return out


for p in primes_from(9619, 3, 3):
    tot = 0; fail = 0
    for t in range(2, p - 1):
        if good(t, p):
            tot += 1; fail += not L.soluble(t, 1, T5, p)
    print('(a) p = %d (3 mod 4): %d good residues, five forms not soluble at %d' % (p, tot, fail))
    ok &= fail == 0
    sys.stdout.flush()
for p in primes_from(67584, 1, 3):
    tot = 0; fail = 0
    while tot < 300:
        t = random.randrange(2, p - 1)
        if good(t, p):
            tot += 1; fail += not L.soluble(t, 1, T5, p, F4)
    print('(b) p = %d (1 mod 4): %d random good residues, four forms not soluble at %d' % (p, tot, fail))
    ok &= fail == 0
    sys.stdout.flush()
for p in primes_from(2370561, 1, 2):
    tot = 0; fail = 0
    while tot < 40:
        t = random.randrange(2, p - 1)
        if good(t, p):
            tot += 1; fail += not L.soluble(t, 1, T5, p)
    print('(c) p = %d (1 mod 4): %d random good residues, five forms not soluble at %d' % (p, tot, fail))
    ok &= fail == 0
    sys.stdout.flush()
print('# matches' if ok else '# DIFFERS')
