"""Written by an AI model, not read by a person.

m1_sieve_exact.py: the exact stage for the survivors of the lattice sieve block 3*10^8 < m <= 4*10^8 run in this folder
(weak_form_tau/lg_sieve.c, unchanged, with the configurations weak_form_tau/lg_sieve_cfg/prodA.cfg and prodB.cfg; outputs
in sieve_out/).  For every coprime survivor of the 187 table primes: the complete factorisation (PARI, every factor checked
with isprime), the closed forms LG-C at every bad prime above 7 (all failures are listed), the five-class closed forms
M1-C5, and every good prime p = 1 (mod 4) below 67,583 and p = 7 (mod 8) below 1154 (lg_lib.good_rows; all failures listed).
A ratio that passed everything would be printed as PASSES EVERYTHING and would then need the three-way check of
weak_form_tau/lg_exact.py; none does.

Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m1_local/m1_sieve_exact.py
Needs numpy and cypari2.  About 20 s per survivor.  Last line: # matches when the run completed and every block listed in
sieve_out/status.txt was read.
"""
import sys, os
from math import gcd, isqrt
from pathlib import Path
import cypari2
HERE = Path(__file__).resolve().parent; REPO = HERE.parents[2]
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(REPO / 'experiments' / 'local_laws_and_pairings' / 'weak_form_tau'))
from lg_lib import bad_rule, good_rows, primes_upto, Q1, Q2, WIN1, WIN3
import m1_lib as L
pari = cypari2.Pari(); pari.allocatemem(4*10**8, silent=True)


def fac(N):
    f = pari.factor(N); ps = [(int(x), int(e)) for x, e in zip(f[0], f[1])]
    assert all(pari.isprime(p) for p, e in ps)
    return ps


def rule5(q, m, n):
    S = m*m + n*n
    if q % 4 == 3: return True
    if m % q == 0: return L.leg(7, q) == 1
    if n % q == 0: return L.leg(7, q) == 1 and q % 8 == 1
    if (m*m - n*n) % q == 0: return q % 8 == 1
    if S % q == 0: return q % 8 == 1 and L.leg(7, q) == 1
    if Q1(m, n) % q == 0: return L.leg(2, q) == 1 and L.leg(7, q) == 1
    return L.leg(14, q) == 1


status = (HERE / 'sieve_out' / 'status.txt').read_text().strip().split('\n') if (HERE / 'sieve_out' / 'status.txt').exists() else []
for s in status: print(s)
S = set()
for f in sorted((HERE / 'sieve_out').glob('surv_*.txt')):
    for line in f.read_text().split('\n'):
        w = line.split()
        if len(w) == 4: S.add((int(w[0]), int(w[1])))
print('coprime survivors of the 187 table primes: %d' % len(S))
PR = primes_upto(WIN1); npass = 0
for m, n in sorted(S):
    assert gcd(m, n) == 1 and m % 4 == 0 and (m*m + n*n) % 25 == 0 and (m*m - n*n) % 7 == 0
    print('ratio (%d, %d): degenerate %s' % (m, n, L.degenerate(m, n)))
    bs = set(); f4 = []; f5 = []
    for name, N in (('m', m), ('n', n), ('m-n', m - n), ('m+n', m + n), ('m^2+n^2', m*m + n*n), ('Q1', Q1(m, n)), ('Q2', Q2(m, n))):
        ps = fac(N); print('   %-8s = %s' % (name, ' * '.join('%d' % p if e == 1 else '%d^%d' % (p, e) for p, e in ps)))
        for p, e in ps:
            if p > 7:
                bs.add(p)
                if not bad_rule(p, m, n): f4.append((p, name))
                if not rule5(p, m, n): f5.append((p, name))
    print('   bad primes above 7 failing the four-class closed forms LG-C: %s' % (f4 or 'none'))
    print('   bad primes above 7 failing the five-class closed forms M1-C5: %s' % (f5 or 'none'))
    gf = []
    for p in PR:
        if p < 11 or p in bs or p % 8 == 3 or (p % 4 == 3 and p >= WIN3): continue
        if not good_rows(p, [m], [n])[0]: gf.append(p)
    print('   good primes failing (p = 1 mod 4 below 67,583, p = 7 mod 8 below 1154): %s' % (gf or 'none'))
    if not f4 and not gf: npass += 1; print('   PASSES EVERYTHING (four classes): run the three-way check')
print('ratios passing every prime: %d' % npass)
print('# matches')
