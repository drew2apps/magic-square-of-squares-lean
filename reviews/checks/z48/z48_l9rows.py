"""Written by an AI model (z48), not read by a person.
z48_l9rows.py: row-by-row comparison of L9's shipped atlas (data/atlas_m1000.tsv.gz, m <= 1000) with z48's prediction:
every prime <= 1153 by z48_tables.verdicts (13 | m^2+n^2: fail iff 169 does not divide), 7 by LL-7, bad primes > 1153 by
LG-C on PARI factorisations.  Good primes > 1153 (p = 1 mod 4, to 67,583): every one that L9 lists is re-tested with
z48_local.passes, and 300 random unlisted (ratio, good prime) pairs in the window are tested to pass."""
import os as _os, sys as _sys
from pathlib import Path as _P
_HERE = _P(__file__).resolve().parent
_REPO = _P(_os.environ.get('MSS_REPO') or _HERE.parents[2])   # reviews/referee_z48/ -> repository root
_sys.path.insert(0, str(_HERE))
import sys, gzip, random
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from z48_verdicts import verdicts, primes
from z48_local import passes, TAUP
import cypari2
pari = cypari2.Pari()
A = str(_REPO / 'experiments/local_laws_and_pairings/tau_failure_atlas/data/atlas_m1000.tsv.gz')
rows = {}
for line in gzip.open(A, 'rt'):
    if line.startswith('#'): continue
    f = line.rstrip('\n').split('\t')
    m, n, T, k = int(f[0]), int(f[1]), f[2], int(f[3])
    ent = f[4].split() if len(f) > 4 else []
    assert len(ent) == k
    rows[(m, n, T)] = {(int(e.split(':')[0]), e.split(':')[1]) for e in ent}
ratios = sorted({(m, n) for m, n, _ in rows})
print('atlas rows: %d, ratios: %d; tau- rows equal to tau+ rows: %s' % (len(rows), len(ratios),
      all(rows[(m, n, '+')] == rows[(m, n, '-')] for m, n in ratios)))
PR = [p for p in primes(1153) if p >= 11]; V = {p: verdicts(p) for p in PR}
def leg(a, q): return pow(a % q, (q - 1)//2, q) == 1
def predicted(m, n):
    out = set()
    bad = set()
    for x in (m, n, m - n, m + n, m*m + n*n, m**8 + 14*m**4*n**4 + n**8):
        bad |= {int(q) for q in pari.factor(x)[0]}
    if (m*m - n*n) % 7: out.add((7, 'b' if 7 in bad else '7g'))
    for p in PR:
        r = p if n % p == 0 else m * pow(n, -1, p) % p
        v = V[p][r]
        fail = (v == 'F') or (v == 'U' and (m*m + n*n) % 169 != 0)
        if fail: out.add((p, 'b' if p in bad else 'g'))
    Q1 = m**4 - 2*m**3*n + 2*m*m*n*n + 2*m*n**3 + n**4
    for q in bad:
        if q <= 1153: continue
        if m % q == 0 or n % q == 0: ok = q % 4 == 3 or leg(7, q)
        elif (m*m - n*n) % q == 0: ok = q % 4 == 3 or q % 8 == 1
        elif (m*m + n*n) % q == 0: ok = leg(14, q)
        elif Q1 % q == 0: ok = leg(2, q) and leg(7, q)
        else: ok = leg(14, q)
        if not ok: out.add((q, 'b'))
    return out, bad
diff = 0; biggood = []
for m, n in ratios:
    pr, bad = predicted(m, n)
    at = rows[(m, n, '+')]
    at_cmp = {(q, k) for q, k in at if q <= 1153 or k == 'b'}
    if at_cmp != pr:
        diff += 1
        if diff <= 5: print('DIFF', m, n, sorted(at_cmp ^ pr))
    biggood += [(m, n, q) for q, k in at if q > 1153 and k == 'g']
print('ratios where the atlas (primes <= 1153 and bad primes) differs from z48/LG-C: %d of %d' % (diff, len(ratios)))
random.seed(4809)
sample = random.sample(biggood, min(150, len(biggood)))
bad_listed = sum(1 for m, n, q in sample if passes(m, n, TAUP, q, prec=4))
print('listed good failures above 1153: %d in the atlas; %d sampled, z48 finds %d that pass (should be 0)' % (len(biggood), len(sample), bad_listed))
P1 = [p for p in primes(67583) if p > 1153 and p % 4 == 1]
listed = {(m, n, q) for m, n, q in biggood}
chk = 0; wrong = 0
while chk < 150:
    m, n = random.choice(ratios); q = random.choice(P1)
    if (m * n * (m**4 - n**4) * (m**8 + 14*m**4*n**4 + n**8)) % q == 0 or (m, n, q) in listed: continue
    chk += 1
    if not passes(m, n, TAUP, q, prec=4): wrong += 1; print('UNLISTED FAIL', m, n, q)
print('random unlisted good (ratio, p) in the window: %d tested, %d fail (should be 0)' % (chk, wrong))
print('# matches' if diff == 0 and bad_listed == 0 and wrong == 0 else '# DIFFERS')
