"""Written by an AI model (z48), not read by a person.
z48_13.py: the prime 13 with 13 | m^2 + n^2, by the precision-tracked decision of z48_local.passes: a verdict computed
from m/n modulo 13^P holds for every ratio in that class.  Classes mu = m/n mod 13^P (n a 13-unit, so n = 1 w.l.o.g.:
the test depends only on (m : n)).  For each valuation w = v_13(m^2 + n^2) = 1..5: all classes mod 13^(w+1) with that
valuation, refined (mod 13^(P+1)) whenever the decision needs more digits."""
import os as _os, sys as _sys
from pathlib import Path as _P
_HERE = _P(__file__).resolve().parent
_REPO = _P(_os.environ.get('MSS_REPO') or _HERE.parents[2])   # reviews/referee_z48/ -> repository root
_sys.path.insert(0, str(_HERE))
import sys, time
from z48_local import passes, Imprecise, TAUP, TAUM
t0 = time.time(); p = 13
def v13(x):
    k = 0
    while x % 13 == 0 and x: x //= 13; k += 1
    return k
summary = {}
for w in range(1, 6):
    P0 = w + 1; M0 = p**P0
    classes = [mu for mu in range(M0) if v13((mu*mu + 1) % M0) == w and (mu*mu + 1) % M0 != 0]
    res = {'pass': 0, 'fail': 0}; maxP = P0; stack = [(mu, P0) for mu in classes]
    while stack:
        mu, P = stack.pop()
        try:
            a = passes(mu, 1, TAUP, p, prec=P, maxdepth=P); b = passes(mu, 1, TAUM, p, prec=P, maxdepth=P)
            assert a == b
            res['pass' if a else 'fail'] += 1; maxP = max(maxP, P)
        except Imprecise:
            stack += [(mu + j * p**P, P + 1) for j in range(p)]
    summary[w] = (len(classes), res, maxP)
    print('v_13(m^2+n^2) = %d: %d classes mod 13^%d; verdicts (after refinement): %s; deepest precision used 13^%d'
          % (w, len(classes), P0, res, maxP))
ok = summary[1][1]['pass'] == 0 and all(summary[w][1]['fail'] == 0 for w in range(2, 6))
print('time %.1f s' % (time.time() - t0))
print('# matches' if ok else '# DIFFERS')
