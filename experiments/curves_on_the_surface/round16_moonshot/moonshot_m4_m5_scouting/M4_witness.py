"""Written by an AI model, not read by a person.

M4_witness.py -- lane M4: the ratios at which the four-class descent with good primes to 600 leaves more than the
degenerate tuples ((2664,73) and (5936,327), reported in exceptional_family XF-8, their twice-square partners, and (5073,2336),
found by M4_scan.py).

For each such ratio and each extra tuple (d0, d8, dL, dU):
 A. the repository's local test (tuple_descent.Local, four forms; it can allow too much, never too little) at every
    prime 600 < p <= PA: the primes at which the extra tuple is NOT allowed (so the tuple is excluded there);
 B. an independent explicit-witness search (m4lib.py: integer points (u, v), exact square test) at every prime
    p <= PA: no witness may be found at a prime of A (a witness would contradict A); where B finds no witness at
    another prime (this happens at the bad prime 5, where the witnesses are not in B's small box) it is printed;
 C. the same tuples with a fifth class d4 in {1, 2} for the centre gamma4 = (1+i)(m+in)(u+iv), repository test at
    the primes below 300: the primes at which both values of d4 are excluded.
Result printed: the least prime that excludes each extra tuple.

Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m4_m5_scouting/M4_witness.py
sympy only.  About 5 minutes.  Not done: a second implementation of the exclusions (B only confirms that the
witness search finds nothing there; an exhaustive proof of exclusion at a good prime p = 1 mod 4 is the finite
enumeration of P^1(F_p) and of the points near the eight zeros, which is what both programs do).
"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parents[2] / 'scripts' / 'census' / 'cover_descent'))
from sympy import primerange, factorint
from m4lib import find_witness, is_witness
from tuple_descent import Local, magic, gmul, sqf, descend
print('Written by an AI model, not read by a person.')
PA = 2000
CASES = [(2664, 73), (2737, 2591), (5073, 2336), (5936, 327), (6263, 5609)]
ok = True
for (m, n) in CASES:
    forms, sup, known = magic(m, n)
    S, used, sizes = descend(forms, sup, known, 600)
    extra = [t for t in S if t not in known]
    bad = sorted(set(factorint(2*m*n*(m*m - n*n)*(m*m + n*n))))
    print('ratio (%d,%d): degenerate tuples %s; extra tuples after the bad primes and the good primes to 600: %s'
          % (m, n, known, extra))
    print('  primes of 2mn(m^2-n^2)(m^2+n^2): %s' % (bad,))
    print('  quotients extra/degenerate: %s' % (sorted(set(tuple(sqf(x*y) for x, y in zip(t, k)) for t in extra for k in known)),))
    ok = ok and len(extra) == 2
    killA = {t: [] for t in extra}
    for p in primerange(601, PA + 1):
        L = Local(forms, p, 3); al = L.allowed()
        for kt in known: ok = ok and (tuple(L.dlabel(d) for d in kt) in al)
        for t in extra:
            if tuple(L.dlabel(d) for d in t) not in al: killA[t].append(p)
    for t in extra:
        missB = [p for p in primerange(2, PA + 1) if find_witness(m, n, t, p) is None]
        und = [p for p in missB if p not in killA[t]]
        print('  extra tuple %s: A: excluded at the primes %s (600 < p <= %d); B: no witness found at %s (p <= %d);'
              % (t, killA[t], PA, missB, PA))
        print('      primes where B finds no witness and A does not exclude (undecided by B; bad primes, where the box of B is too small): %s' % (und,))
        ok = ok and len(killA[t]) > 0 and set(killA[t]) <= set(missB) and all(q in bad for q in und)
    for kt in known:
        missB = [p for p in primerange(2, PA + 1) if find_witness(m, n, kt, p) is None]
        print('  degenerate tuple %s: no witness found at %s (p <= %d)' % (kt, missB, PA)); ok = ok and not missB
    c = gmul((1, 1), (m, n)); f5 = forms + [(gmul(c, (1, 0)), gmul(c, (0, 1)))]
    k5 = sorted(set(kt + (d4,) for kt in known for d4 in (1, 2) for (u, v) in ((1, 1), (-1, 1), (0, 1), (1, 0))
                    if all(is_witness(m, n, kt + (d4,), u, v, p) for p in (2, 3, 5, 7, 11, 13))))
    killers = {t: [] for t in extra}; degen_ok = True
    for p in primerange(2, 300):
        L = Local(f5, p, 12 if p == 2 else (6 if p < 50 else 3)); al = L.allowed()
        for kt in k5: degen_ok = degen_ok and (tuple(L.dlabel(d) for d in kt) in al)
        for t in extra:
            if not any(tuple(L.dlabel(d) for d in t + (d4,)) in al for d4 in (1, 2)): killers[t].append(p)
    print('  C: five forms: degenerate five-tuples %s pass every prime below 300: %s' % (k5, degen_ok))
    for t in extra:
        print('  C: five forms: extra tuple %s excluded for both d4 at the primes %s' % (t, killers[t]))
        ok = ok and len(killers[t]) > 0
    ok = ok and degen_ok and len(k5) == 2
print('conclusion: at each of the five ratios the extra tuples are excluded by a good prime between 600 and %d (see the lines A);' % PA)
print('            with these primes the four-class descent set is the set of degenerate tuples.')
print('# matches' if ok else '# DIFFERS')
