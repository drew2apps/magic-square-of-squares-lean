"""Written by an AI model (z48), not read by a person.
z48_unif.py: per-prime check of the density model on the 337,125 admissible non-degenerate ratios with m <= 20,000:
observed number passing at p (z48 verdicts; 13 with the 169 rule) against (passing density) * count, for each p
separately and for the cumulative products used in LG.md 10.2 (11..17, 11..29, 11..41, 11..61)."""
import os as _os, sys as _sys
from pathlib import Path as _P
_HERE = _P(__file__).resolve().parent
_REPO = _P(_os.environ.get('MSS_REPO') or _HERE.parents[2])   # reviews/referee_z48/ -> repository root
_sys.path.insert(0, str(_HERE))
import sys, math
import numpy as np
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from z48_verdicts import verdicts, primes
H = 20000; Ms, Ns = [], []
for m in range(4, H + 1, 4):
    n = np.arange(1, m, dtype=np.int64)
    k = ((m*m + n*n) % 25 == 0) & ((m*m - n*n) % 7 == 0) & (np.gcd(m, n) == 1)
    Ms.append(np.full(int(k.sum()), m)); Ns.append(n[k])
M = np.concatenate(Ms); N = np.concatenate(Ns); S = M*M + N*N
r = np.round(np.sqrt(S.astype(float))).astype(np.int64); keep = r*r != S; M, N, S = M[keep], N[keep], S[keep]
T = len(M); print('ratios: %d' % T)
cum = np.ones(T, bool); dens_cum = 1.0
for p in [p for p in primes(61) if p >= 11]:
    V = verdicts(p); inv = np.zeros(p, np.int64); inv[1:] = [pow(x, -1, p) for x in range(1, p)]
    res = np.where(N % p == 0, p, (M % p) * inv[N % p] % p)
    ok = (V == 'P')[res]
    dens = (V == 'P').sum() / (p + 1)
    if p == 13:
        ok |= (V == 'U')[res] & (S % 169 == 0); dens = ((V == 'P').sum() + 2/13) / (p + 1)
    cum &= ok; dens_cum *= dens
    e = T * dens; sd = math.sqrt(e * (1 - dens))
    ec = T * dens_cum
    print('p = %2d: pass %6d, expected %8.1f (z = %+.2f); cumulative 11..%d: %6d, expected %8.1f (z = %+.2f)'
          % (p, ok.sum(), e, (ok.sum() - e) / sd, p, cum.sum(), ec, (cum.sum() - ec) / math.sqrt(ec)))
# where does the deficit sit?  class counts mod 17 and mod 61 against T/(p+1), and the same for ALL coprime pairs
for p in (17, 61):
    inv = np.zeros(p, np.int64); inv[1:] = [pow(x, -1, p) for x in range(1, p)]
    res = np.where(N % p == 0, p, (M % p) * inv[N % p] % p)
    cnt = np.bincount(res, minlength=p + 1); e = T / (p + 1)
    V = verdicts(p)
    print('p = %d: class counts / expected: pass classes %s; fail classes min %.4f max %.4f; chi2 = %.1f on %d dof'
          % (p, ['%d:%.4f' % (x, cnt[x] / e) for x in range(p + 1) if V[x] == 'P'],
             min(cnt[x] / e for x in range(p + 1) if V[x] != 'P'), max(cnt[x] / e for x in range(p + 1) if V[x] != 'P'),
             float(((cnt - e)**2 / e).sum()), p))
# the deficit sits in the class of the degenerate ratio (4 : 3): recompute with that class removed at each p
print('with the class of (4:3) mod p removed (expected from the other classes):')
for p in [p for p in primes(61) if p >= 13 and p not in (19, 43, 59)]:
    V = verdicts(p); inv = np.zeros(p, np.int64); inv[1:] = [pow(x, -1, p) for x in range(1, p)]
    res = np.where(N % p == 0, p, (M % p) * inv[N % p] % p); r43 = 4 * pow(3, -1, p) % p
    sel = res != r43; Tp = int(sel.sum())
    ok = (V == 'P')[res]
    kk = (V == 'P').sum() - 1
    if p == 13:
        ok |= (V == 'U')[res] & (S % 169 == 0); kk = kk + 2/13
    dens = kk / p; e = Tp * dens; sd = math.sqrt(e * (1 - dens))
    print('  p = %2d: pass %6d of %6d, expected %8.1f (z = %+.2f); class of (4:3) holds %.4f of the expected share'
          % (p, int((ok & sel).sum()), Tp, e, ((ok & sel).sum() - e) / sd, (~sel).sum() / (T / (p + 1))))
