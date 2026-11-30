"""Written by an AI model (z48), not read by a person.
z48_ctl.py: independent recount of the sieve controls (m <= 20,000) from z48's own verdict tables (z48_tables.verdicts,
depth-1 exact) and z48_13's result at 13 (13 || m^2+n^2 fails; 169 | m^2+n^2 taken as passing, as in the sieve).
Compares the set of coprime survivors (degenerate ones included) with the union of lg_sieve's ctl_A_P/ctl_B_P outputs."""
import os as _os, sys as _sys
from pathlib import Path as _P
_HERE = _P(__file__).resolve().parent
_REPO = _P(_os.environ.get('MSS_REPO') or _HERE.parents[1])   # reviews/referee_z48/ -> repository root
_sys.path.insert(0, str(_HERE))
import sys, time
import numpy as np
from z48_verdicts import verdicts, primes
t0 = time.time(); H = 20000
O = (sys.argv[1] if len(sys.argv) > 1 else '.') + '/'   # folder with lg_sieve's ctl_[AB]_P.txt
M_, N_ = [], []
for m in range(4, H + 1, 4):
    n = np.arange(1, m, dtype=np.int64)
    k = ((m*m + n*n) % 25 == 0) & ((m*m - n*n) % 7 == 0) & (np.gcd(m, n) == 1)
    M_.append(np.full(k.sum(), m)); N_.append(n[k])
M = np.concatenate(M_); N = np.concatenate(N_)
S = np.sqrt((M*M + N*N).astype(np.float64)); r = np.round(S).astype(np.int64); deg = r*r == M*M + N*N
print('admissible coprime ratios 0 < n < m <= %d (4 | m, 25 | m^2+n^2, 7 | m^2-n^2): %d, of which degenerate %d, non-degenerate %d'
      % (H, len(M), deg.sum(), (~deg).sum()))
keep = np.ones(len(M), bool)
PR = [p for p in primes(1153) if p >= 11]
res = {}
for p in PR:
    V = verdicts(p)
    if p == 13:
        T = V == 'P'
        idx = np.where(N % p == 0, p, (M * np.array([pow(int(x), -1, p) if x % p else 0 for x in N % p])) % p)
        ok = T[idx] | (((M*M + N*N) % 169) == 0)
    else:
        T = V != 'F'                      # 'U' never occurs for p != 13
        inv = np.zeros(p, np.int64); inv[1:] = [pow(x, -1, p) for x in range(1, p)]
        idx = np.where(N % p == 0, p, (M * inv[N % p]) % p)
        ok = T[idx]
    keep &= ok
    if p in (17, 29, 41, 61, 1153):
        res[p] = set(zip(M[keep].tolist(), N[keep].tolist()))
        nd = sum(1 for a, b in res[p] if not deg[(M == a) & (N == b)].any()) if len(res[p]) < 5000 else None
        print('  survivors of all table primes <= %d: %d (non-degenerate: %s)' % (p, len(res[p]), nd if nd is not None else
              int((keep & ~deg).sum())))
allok = True
for p in (17, 29, 41, 61):
    theirs = set()
    for s in 'AB':
        for line in open(O + 'ctl_%s_%d.txt' % (s, p)):
            a, b = line.split()[:2]; theirs.add((int(a), int(b)))
    same = theirs == res[p]; allok &= same
    print('  P = %d: lg_sieve control survivors (A + B) = %d; identical to z48 set: %s' % (p, len(theirs), same))
print('survivors of every table prime 11..1153 with m <= %d: %s' % (H, sorted(res[1153])))
print('time %.1f s' % (time.time() - t0))
print('# matches' if allok else '# DIFFERS')
