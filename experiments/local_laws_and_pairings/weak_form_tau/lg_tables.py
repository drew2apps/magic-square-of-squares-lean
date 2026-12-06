"""Written by an AI model, not read by a person.

lg_tables.py: writes the configuration files of lg_sieve.c into the folder lg_sieve_cfg/ (created next to this script).
A configuration is a wheel (slots: modulus q and the passing projective classes as linear conditions c1 m + c2 n = 0 mod q)
and an ordered list of test primes with their tables T[r], r = m/n mod p, index p for n = 0 (1 = not excluded).
Tables: lg_lib.table (closed forms LG-C at bad residues, enumeration of P^1(F_p) at good residues).
  prodA.cfg : wheel 4, 25, 7, 13 (the 4 classes passing at first order), 17, 29, 37, 41, 61; tests: all other primes 23..1153
              with a class that fails, in the order of increasing density.
  prodB.cfg : the same with slot 13 replaced by the two classes modulo 169 with 169 | m^2 + n^2.
  ctlA_P.cfg, ctlB_P.cfg (P = 17, 29, 41, 61): the same wheel/tests restricted to the primes <= P (controls).
  plantA.cfg: prodA with the class of the planted ratio (m, n) = (1000028, n), n the first admissible odd n > 300000, forced to 1 in every table.
Run from the repository root:  python3 -I experiments/local_laws_and_pairings/weak_form_tau/lg_tables.py
Last line: # matches / # DIFFERS (the densities are compared with lg_search.txt).
"""
import sys, hashlib
from math import gcd
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from lg_lib import table, primes_upto
B = 1153; WHEELP = [13, 17, 29, 37, 41, 61]
OUT = HERE / 'lg_sieve_cfg'; OUT.mkdir(exist_ok=True)
TB = {p: table(p)[0] for p in primes_upto(B) if p >= 11}
dens = {p: float(TB[p].sum())/(p + 1) for p in TB}
def classes(p, T): return [(0, 1) if r == p else (1, (-r) % p) for r in range(p + 1) if T[r]]
def write(name, slot13, pmax, plant=None):
    T = {p: TB[p].copy() for p in TB if p <= pmax}
    if plant:
        m, n = plant
        for p in T: T[p][p if n % p == 0 else (m*pow(n, -1, p)) % p] = True
    slots = [(4, [(1, 0)]), (25, [(1, 25 - 7), (1, 25 - 18)]), (7, [(1, 6), (1, 1)])]
    if slot13 == 'A': slots.append((13, classes(13, T[13])))
    else: slots.append((169, [(1, (-r) % 169) for r in range(169) if (r*r + 1) % 169 == 0]))
    for p in WHEELP[1:]:
        if p <= pmax: slots.append((p, classes(p, T[p])))
    tests = sorted([p for p in T if p not in WHEELP and not T[p].all()], key=lambda p: (dens[p], p))
    L = ['WHEEL %d' % len(slots)]
    for q, cl in slots:
        L.append('%d %d' % (q, len(cl))); L += ['%d %d' % c for c in cl]
    dummy = max(0, 2 - len(tests)); L.append('TEST %d' % (len(tests) + dummy))
    for p in tests: L.append('%d %s' % (p, ''.join('1' if x else '0' for x in T[p])))
    for _ in range(dummy): L.append('3 1111')
    (OUT / name).write_text('\n'.join(L) + '\n')
    nl = 1
    for q, cl in slots: nl *= len(cl)
    return nl, tests
nlA, tests = write('prodA.cfg', 'A', B); nlB, _ = write('prodB.cfg', 'B', B)
for P in (17, 29, 41, 61): write('ctlA_%d.cfg' % P, 'A', P); write('ctlB_%d.cfg' % P, 'B', P)
PLANT = (1000028, next(n for n in range(300001, 10**6, 2) if (1000028**2 + n*n) % 25 == 0 and (1000028**2 - n*n) % 7 == 0 and gcd(1000028, n) == 1))
m, n = PLANT; assert m % 4 == 0 and (m*m + n*n) % 25 == 0 and (m*m - n*n) % 7 == 0 and gcd(m, n) == 1
write('plantA.cfg', 'A', B, PLANT)
prod = 1.0
for p in TB: prod *= dens[p]
print('table primes 11..%d: %d; product of the densities: %.3e (lg_search.txt: 1.55e-14)' % (B, len(TB), prod))
print('planted ratio:', PLANT)
print('wheel slots: 4, 25, 7, 13 or 169, %s; lattices: %d (A), %d (B)' % (WHEELP[1:], nlA, nlB))
print('test primes (%d), in order: %s ...' % (len(tests), tests[:14]))
print('densities of the first test primes:', ', '.join('%d: %.3f' % (p, dens[p]) for p in tests[:8]))
for f in sorted(OUT.iterdir()): print('  %s sha256 %s' % (f.name, hashlib.sha256(f.read_bytes()).hexdigest()[:16]))
print('# matches' if abs(prod/1.55e-14 - 1) < 0.01 else '# DIFFERS')
