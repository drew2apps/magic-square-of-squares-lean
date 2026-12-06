"""Written by an AI model (z48), not read by a person.

z48_tables.py: an independent, exact check of every exclusion in the configuration files that lg_sieve.c reads
(weak_form_tau/lg_sieve_cfg/prodA.cfg, prodB.cfg).  For every table prime 11 <= p <= 1153 and every residue
r = m/n in P^1(F_p) it decides, from (m, n) modulo p only, whether tau+ = (2,1,1,7) passes at p:

  For each point P of P^1(F_p) take the 8 (p = 1 mod 4) or 4 (p = 3 mod 4) component values mod p.
  p = 1 mod 4: P is dead if two non-zero values d_j*g_j^(+-)(P) have different Legendre symbols; P passes if it is
    not dead and at most one value is 0 (the zero component has a simple root in the residue disc of P, since no
    component is identically 0 mod p, and takes every square class there; the others are units of fixed class).
  p = 3 mod 4: P is dead if some non-zero norm is a non-square; passes if all four norms are non-zero squares.
  Otherwise P is undecided.  Residue verdict: PASS if some point passes, FAIL if every point is dead, else UNDEC.
  A FAIL or PASS verdict depends only on (m, n) mod p, so it holds for every valuation of the bad factor.
(This is the depth-1 level of z48_local.passes; agreement with it is checked on random lifts below.)

Then: every 0 entry of a TEST table, and every residue left out of a wheel slot (13, 17, 29, 37, 41, 61), must be FAIL,
except the two residues r with r^2 + 1 = 0 mod 13 (13 | m^2 + n^2), treated by z48_13.py.
tau- is not run separately: z48_local checks LL-S (tau+ and tau- agree) on random cases.
"""
import os as _os, sys as _sys
from pathlib import Path as _P
_HERE = _P(__file__).resolve().parent
_REPO = _P(_os.environ.get('MSS_REPO') or _HERE.parents[2])   # reviews/referee_z48/ -> repository root
_sys.path.insert(0, str(_HERE))
import sys, random, time
import numpy as np
from z48_local import passes, TAUP
from z48_verdicts import verdicts, primes
CFG = str(_REPO / 'experiments/local_laws_and_pairings/weak_form_tau/lg_sieve_cfg') + '/'
t0 = time.time()

def parse(fn):
    tok = open(fn).read().split(); i = 0
    assert tok[i] == 'WHEEL'; ns = int(tok[i + 1]); i += 2; slots = []
    for _ in range(ns):
        q, k = int(tok[i]), int(tok[i + 1]); i += 2
        cl = [(int(tok[i + 2*j]), int(tok[i + 2*j + 1])) for j in range(k)]; i += 2*k; slots.append((q, cl))
    assert tok[i] == 'TEST'; nt = int(tok[i + 1]); i += 2; tests = {}
    for _ in range(nt):
        p, s = int(tok[i]), tok[i + 1]; i += 2; tests[p] = s
    return slots, tests

ok_all = True
for name in ('prodA.cfg', 'prodB.cfg'):
    slots, tests = parse(CFG + name)
    print('%s: wheel moduli %s; %d test primes' % (name, [q for q, _ in slots], len(tests)))
    nzero = 0; bad = []; extra = 0
    for p, s in tests.items():
        V = verdicts(p)
        for r in range(p + 1):
            if s[r] == '0':
                nzero += 1
                if V[r] != 'F': bad.append((p, r, V[r]))
            elif V[r] == 'F':
                extra += 1
    print('  TEST tables: %d zero entries, all FAIL by z48: %s; entries 1 that z48 finds FAIL: %d' % (nzero, not bad, extra))
    if bad: print('  NOT FAIL:', bad[:20]); ok_all = False
    for q, cl in slots:
        if q in (4, 25, 7, 169): continue
        p = q; V = verdicts(p)
        inwheel = set()
        for c1, c2 in cl:
            inwheel.add(p if c1 % p == 0 else (-c2 * pow(c1, -1, p)) % p)
        left = [r for r in range(p + 1) if r not in inwheel]
        notF = [(r, V[r]) for r in left if V[r] != 'F' and not (p == 13 and r < 13 and (r*r + 1) % 13 == 0)]
        wheel_notP = [(r, V[r]) for r in inwheel if V[r] != 'P']
        print('  wheel %d: %d classes kept, %d left out; left out and not FAIL (13: m^2+n^2 residues excepted): %s; kept and not PASS: %s'
              % (p, len(inwheel), len(left), notF, wheel_notP))
        if notF: ok_all = False
# the primes 11..1153 whose table is all ones (not tested): how many residues does z48 find FAIL there (should be 0)
slots, tests = parse(CFG + 'prodA.cfg'); wheelp = {q for q, _ in slots}
untested = [p for p in primes(1153) if p >= 11 and p not in tests and p not in wheelp]
fails_untested = sum(int((verdicts(p) == 'F').sum()) for p in untested)
und_total = {}
for p in [p for p in primes(1153) if p >= 11]:
    V = verdicts(p); u = int((V == 'U').sum())
    if u: und_total[p] = u
print('untested table primes: %d (all-ones tables); FAIL residues there by z48: %d' % (len(untested), fails_untested))
print('residues UNDEC at depth 1 (prime: count): %s' % und_total)
# depth-1 verdicts vs the full test z48_local.passes on random lifts (both tau+ and LL-S tau-)
random.seed(4802); chk = 0; dis = 0
for p in random.sample([p for p in primes(400) if p >= 11], 25):
    V = verdicts(p)
    for _ in range(12):
        r = random.randrange(p + 1)
        if V[r] == 'U': continue
        k = random.randrange(1, 4)
        if r < p: m, n = r + p**k * random.randrange(1, 10**4), 1 + p * random.randrange(10**4)
        else: m, n = 1 + p * random.randrange(10**4), p**k * random.randrange(1, 10**3)
        from math import gcd
        if gcd(m, n) != 1: continue
        chk += 1
        if passes(m, n, TAUP, p) != (V[r] == 'P'): dis += 1; print('DIFF', p, r, m, n)
print('depth-1 verdicts vs z48_local.passes on random lifts: %d checks, %d differ' % (chk, dis))
print('time %.1f s' % (time.time() - t0))
print('# matches' if ok_all and dis == 0 and fails_untested == 0 else '# DIFFERS')
