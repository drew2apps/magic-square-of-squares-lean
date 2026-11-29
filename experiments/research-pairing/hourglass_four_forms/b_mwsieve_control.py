"""Written by an AI model, not read by a person.

Soundness control for b_mwsieve.py.  On the chosen quotient the 2-descent class already implies three of the four
square conditions for every point of the coset M0 + 2E(Q).  So if the sieve is run with only those three conditions,
NO class may be removed: every class (b mod L0, s) must survive the base stage.  (With the fourth condition switched
on the same code leaves only the trivial classes: b_mwsieve.txt.)  The trivial classes surviving the full sieve are
the positive control; this is the negative one.
Run from the repository root:  python3 -I experiments/research-pairing/hourglass_four_forms/b_mwsieve_control.py
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from dplib import gmul, gpow, gprime
import b_mwsieve as S

ok = True
cases = [('p=5 k=1 D', (3, 4)), ("p=5 k=1 D'", gmul((3, 4), (1, 1))), ('p=13 k=1 D', gpow(gprime(13), 2)),
         ('p=17 k=1 D', gpow(gprime(17), 2)), ("p=29 k=1 D'", gmul(gpow(gprime(29), 2), (1, 1))), ('P=(7,3)', (7, 3)),
         ('P=(2,1)', (2, 1)), ('P=(5,2)', (5, 2))]
for name, P in cases:
    nm, P, res, msg = S.run_case(name, P, control=True)
    if res is None: print(name, P, msg); continue
    good = res['nsurv'] == res['total']
    ok = ok and good
    print('%-14s P=%s %s rank %d: three implied conditions only, %d sieve primes in the base stage: %d of %d classes survive  %s' % (
        name, P, res['curve'], res['rank'], res['nprimes'], res['nsurv'], res['total'], 'ok' if good else 'FAIL'))
print('# matches' if ok else '# DIFFERS')
