#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.
X9's claim that RankZeroGen.Cert.check, with tables for all prime powers M <= 10^4 of the primes of S, leaves 109
classes of (991,263) (4 Selmer + 105): own transcription of the Lean semantics (realExcluded, excludedAt as in
LeanRank/RankZeroGen.lean, lines 40-47 and 88-94), numpy, all 2^17 classes of classesOf S1 x classesOf S2."""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[1]
import json, time, numpy as np
import descent as D
e2, e3 = 42978642333, -43697445792
S1 = D.primes_of(e2*e3); S2 = D.primes_of(e2*(e2 - e3))
def classes(S):
    out = []
    for mask in range(1 << len(S)):
        d = 1
        for i, p in enumerate(S):
            if mask >> i & 1: d *= p
        out.append(d)
    return out + [-d for d in out]
def realExcluded(d1, d2):
    L = [(0, d1 > 0), (e2, d2 > 0), (e3, d1*d2 > 0)]
    return any(u[1] and not v[1] and v[0] <= u[0] for u in L for v in L)
mods = []
for p in sorted(set(S1) | set(S2)):
    M = p
    while M <= 10**4:
        mods.append((p, M)); M *= p
tabs = {}
for p, M in mods:
    k = np.arange(M, dtype=np.int64); L = np.unique((k*k) % M)
    inL = np.zeros(M, dtype=bool); inL[L] = True
    tabs[M] = (p, L, inL)
order = sorted(mods, key=lambda pm: len(tabs[pm[1]][1]))
def excludedAt(d1, d2, M):
    p, L, inL = tabs[M]
    a, b, c, d = d1 % M, d2 % M, e2 % M, e3 % M
    s = L[:, None]; q = L[None, :]
    n = (a*s) % M
    prim = ~(((n % p) == 0) & ((q % p) == 0))
    v1 = (a*s - c*q) % M
    D2L = np.zeros(M, dtype=bool); D2L[(b*L) % M] = True
    v2 = ((a*b % M)*((a*s - d*q) % M)) % M
    ok = prim & D2L[v1] & inL[v2]
    return not ok.any()
t0 = time.time()
surv = []; first = {}
for d1 in classes(S1):
    for d2 in classes(S2):
        if realExcluded(d1, d2): first['R'] = first.get('R', 0) + 1; continue
        hit = None
        for p, M in order:
            if excludedAt(d1, d2, M): hit = M; break
        if hit is None: surv.append((d1, d2))
        else: first[hit] = first.get(hit, 0) + 1
print('classes %d; survivors of Cert.check semantics with all prime powers <= 10^4: %d (%.0f s)' %
      (len(classes(S1))*len(classes(S2)), len(surv), time.time() - t0))
print('first excluding table:', dict(sorted(first.items(), key=lambda kv: str(kv[0]))))
json.dump(dict(survivors=surv), open('lean_sem991_out.json', 'w'))
txt = open(str(_I16A_ROOT)+"/experiments/research-pairing/x9_plain_descent_routes/lean_sem_991.json").read(); x9 = json.loads(txt[txt.index("{"):])
print("equal to X9 survivor set:", set(map(tuple, x9["good"])) == set(map(tuple, surv)))
