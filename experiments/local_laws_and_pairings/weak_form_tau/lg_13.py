"""Written by an AI model, not read by a person.

lg_13.py: the cases of Theorem LG-C that are only tested, at the prime 13: 13 | m^2 + n^2 (rule: pass iff 169 | m^2 + n^2)
and 13 | Q1 Q2 (rule: Q1 fail, Q2 pass, as (2/13) = (7/13) = -1), against ll_lib.exact_allowed.
Run from the repository root:  python3 -I experiments/local_laws_and_pairings/weak_form_tau/lg_13.py     (seed 13)
Last line: # matches / # DIFFERS.
"""
import sys, random
from math import gcd
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'local_law_2_5'))
from ll_lib import exact_allowed, tuple_label, TAU, sqrt_m1, vp
def passes(p, m, n):
    al = exact_allowed(p, m, n)
    a = tuple_label(TAU['tau+'], p) in al; assert a == (tuple_label(TAU['tau-'], p) in al)
    return a
def Q1(m, n): return m**4 - 2*m**3*n + 2*m*m*n*n + 2*m*n**3 + n**4
def Q2(m, n): return m**4 + 2*m**3*n + 2*m*m*n*n - 2*m*n**3 + n**4
rng = random.Random(13); p = 13; ok = True
seen = set(); bad = 0; io = sqrt_m1(p, 12)
for a in (1, 2, 3, 4):
    for s in (1, -1):
        for _ in range(15):
            x = rng.randrange(1, 10**6); w = rng.randrange(1, 10**6)
            if x % p == 0 or w % p == 0: continue
            m, n = (s*io*x + p**a*w) % p**12, x
            g = gcd(m, n); m //= g; n //= g
            if (m, n) in seen: continue
            seen.add((m, n)); bad += passes(p, m, n) != (vp(m*m + n*n, p) >= 2)
print('13 | m^2 + n^2: %d distinct ratios (valuations 1 to 4), %d against "pass iff 169 | m^2 + n^2"' % (len(seen), bad)); ok &= bad == 0
for name, Q, want in (('Q1', Q1, False), ('Q2', Q2, True)):
    seen = set(); bad = 0; ev = 0
    for mod in (p, p*p, p**3):
        for mu in [x for x in range(mod) if Q(x, 1) % mod == 0]:
            for _ in range(6 if mod == p else 3):
                n = rng.randrange(1, 10**5)
                if n % p == 0: continue
                m = (mu*n) % mod + mod*rng.randrange(1, 10**4)
                if gcd(m, n) != 1 or (m, n) in seen: continue
                seen.add((m, n)); ev += vp(Q(m, n), p) % 2 == 0; bad += passes(p, m, n) != want
    print('13 | %s: %d distinct ratios (%d with even valuation), %d against the rule (%s)' % (name, len(seen), ev, bad, 'pass' if want else 'fail')); ok &= bad == 0
print('# matches' if ok else '# DIFFERS')
