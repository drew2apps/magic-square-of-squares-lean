"""Written by an AI model, not read by a person.

lg_exact.py: the exact stage for the survivors of lg_sieve (files lg_sieve_out/surv_*.txt).  For every coprime survivor:
  0. degenerate (m^2 + n^2 a square) or not; the congruences 4 | m, 25 | m^2 + n^2, 7 | m^2 - n^2;
  1. the closed forms LG-C at every prime > 7 of m, n, m-n, m+n, m^2+n^2, Q1, Q2 (complete factorisation, PARI; every
     factor checked with PARI isprime);
  2. every good prime p = 1 mod 4 below 67,583 and p = 7 mod 8 below 1154 (enumeration of P^1(F_p), lg_lib.good_rows);
  3. only if 1 and 2 pass: ll_lib.exact_allowed at 2, 3, 5, 7, at every bad prime below XB and every good prime below GB,
     and the repository's exact_local.allowed_at at the same primes (three ways).
Prints the first failure of each survivor and the list of ratios that pass everything.
Run from the repository root:  python3 -I experiments/local_laws_and_pairings/weak_form_tau/lg_exact.py
Last line: # matches (the run completed and the control (4, 3) passes everything, if present) / # DIFFERS.
"""
import sys, os
from math import gcd, isqrt
from pathlib import Path
import cypari2
HERE = Path(__file__).resolve().parent; REPO = HERE.parent.parent.parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / 'local_law_2_5')); sys.path.insert(0, str(REPO / 'experiments' / 'census_extended' / 'stress_test_and_degenerate_types' / 'g1'))
os.environ['MSS_REPO'] = str(REPO)
from lg_lib import bad_rule, good_rows, primes_upto, Q1, Q2, WIN1, WIN3
import ll_lib as LL
pari = cypari2.Pari()
XB, GB = 3000, 1500
PR = primes_upto(WIN1)
def fac(N):
    f = pari.factor(N); ps = [int(x) for x in f[0]]
    assert all(pari.isprime(p) for p in ps)
    return ps
def stage12(m, n):
    bs = set()
    for name, N in (('mn', m*n), ('m2-n2', m*m - n*n), ('m2+n2', m*m + n*n), ('Q1', Q1(m, n)), ('Q2', Q2(m, n))):
        ps = [p for p in fac(N) if p > 7]; bs |= set(ps)
        fails = [p for p in ps if not bad_rule(p, m, n)]
        if fails: return 'bad prime %d of %s' % (min(fails), name), bs
    for p in PR:
        if p < 11 or p in bs or p % 8 == 3 or (p % 4 == 3 and p >= WIN3): continue
        if not good_rows(p, [m], [n])[0]: return 'good prime %d' % p, bs
    return None, bs
def three_ways(m, n, bs):
    import exact_local as X
    TD = X.TD
    out = []
    forms = [((0, n), (m, 0)), ((0, -m), (n, 0)), (TD.gmul((1, 1), (m, -n)), TD.gmul((1, 1), (-n, m))), (TD.gmul((1, 1), (m, n)), TD.gmul((1, 1), (n, m)))]
    plist = [2, 3, 5, 7] + sorted(p for p in bs if p < XB) + [p for p in PR if 11 <= p < GB and p not in bs]
    for p in plist:
        a = all(LL.tuple_label(t, p) in LL.exact_allowed(p, m, n) for t in LL.TAU.values())
        L, al = X.allowed_at(forms, p)
        if p == 2: conv = {L.dlabel(d): LL.dlabel(d, 2) for d in (1, 2, 3, 6)}
        elif p % 4 == 1: conv = {(v, c): v + 2*c for v in (0, 1) for c in (0, 1)}
        else: conv = {(v, 0): v for v in (0, 1)}
        rep = set(tuple(conv[l] for l in t) for t in al)
        b = all(LL.tuple_label(t, p) in rep for t in LL.TAU.values())
        if not (a and b): out.append((p, a, b))
    return len(plist), out
S = set()
for f in sorted((HERE / 'lg_sieve_out').glob('surv_*.txt')):
    for line in f.read_text().split('\n'):
        w = line.split()
        if len(w) == 4: S.add((int(w[0]), int(w[1])))
ok = True; passers = []
print('%d distinct coprime survivors of the table primes in lg_sieve_out/surv_*.txt' % len(S))
for m, n in sorted(S):
    c = m*m + n*n; deg = isqrt(c)**2 == c
    assert gcd(m, n) == 1 and m % 4 == 0 and c % 25 == 0 and (m*m - n*n) % 7 == 0
    why, bs = stage12(m, n)
    line = '  (%d, %d)%s: ' % (m, n, ' DEGENERATE' if deg else '')
    if why: print(line + 'fails at ' + why); ok &= not deg
    else:
        k, bad = three_ways(m, n, bs)
        print(line + 'passes the closed forms at all %d bad primes > 7 and every good prime in the window; ll_lib and exact_local at %d primes: %s'
              % (len(bs), k, 'all pass' if not bad else 'FAIL at %s' % bad))
        if not bad: passers.append((m, n, deg))
        else: ok = False
print('ratios passing everything: %s' % passers)
print('non-degenerate ratios passing everything: %d' % sum(1 for x in passers if not x[2]))
print('# matches' if ok else '# DIFFERS')
