"""Written by an AI model (z48), not read by a person.
z48_density.py: the product of the local densities over 11 <= p <= 1153 from z48's own verdict tables (density of a
projective class among coprime pairs: 1/(p+1); at 13 the two residues with 13 | m^2+n^2 count with weight 1/13, the
share of 169 | m^2+n^2), the expected count N(H) * product for H = 3e8 (N(H) = (3/pi^2) H^2 / 360, the coprime pairs
with n < m <= H, 4 | m, 25 | m^2+n^2, 7 | m^2-n^2), and the Poisson probability of observing at most 1."""
import os as _os, sys as _sys
from pathlib import Path as _P
_HERE = _P(__file__).resolve().parent
_REPO = _P(_os.environ.get('MSS_REPO') or _HERE.parents[2])   # reviews/referee_z48/ -> repository root
_sys.path.insert(0, str(_HERE))
import sys, math
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from z48_verdicts import verdicts, primes
prod = 1.0
for p in [p for p in primes(1153) if p >= 11]:
    V = verdicts(p); k = float((V == 'P').sum())
    if p == 13: k += 2 / 13
    prod *= k / (p + 1)
H = 3e8; N = 3 / math.pi**2 * H * H / 360
lam = N * prod
print('product of densities 11..1153: %.4e (lg_tables: 1.552e-14); N(3e8) = %.3e; expected survivors %.3f (LG: 1.18)' % (prod, N, lam))
print('Poisson(%.2f): P(X <= 1) = %.3f, P(X = 0) = %.3f, P(X >= 2) = %.3f' % (lam, math.exp(-lam) * (1 + lam), math.exp(-lam), 1 - math.exp(-lam) * (1 + lam)))
