# Written with Claude (an AI model). Tier D. push3_search step 1: independent exact W-check.
# For each pair (tau, sigma) of Gaussian integers, build Z1..Z4 from the DEFINITIONS (Gaussian multiplication, no
# closed-form norm formula), take norms, test perfect squares with math.isqrt. Also cross-checks the closed formulas
# of the brief on every pair (assert), counts pairs with k corners square, and records any W-point.
# Release 0.9.2 (R092): an independent exact W-check of a candidate (tau, sigma). Supports the LEDGER row "Searches
# and censuses of W" (section "The surface W", tier D); README: experiments/exceptional_locus/surface_w/README.md. Run
# from this folder.
import json, math, sys, time

import os as _os, sys as _sys; _sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', 'lib'))
from swlib import gmul, issq
def gconj(x): return (x[0], -x[1])
def gadd(x, y): return (x[0]+y[0], x[1]+y[1])
def gsc(k, x): return (k*x[0], k*x[1])
def gnorm(x): return x[0]*x[0] + x[1]*x[1]

def corners(r, s, p, q):
    tau, sig = (r, s), (p, q)
    s1, s2 = gmul(tau, tau); t1, t2 = gmul(sig, sig)
    S2, Sb2 = gmul(sig, sig), gmul(gconj(sig), gconj(sig))
    T2, Tb2 = gmul(tau, tau), gmul(gconj(tau), gconj(tau))
    Z1 = gadd(gsc(s1, S2), gsc(s2, Sb2)); Z2 = gadd(gsc(s1, S2), gsc(-s2, Sb2))
    Z3 = gadd(gsc(t1, T2), gsc(t2, Tb2)); Z4 = gadd(gsc(t1, T2), gsc(-t2, Tb2))
    return [gnorm(Z) for Z in (Z1, Z2, Z3, Z4)], (s1, s2, t1, t2)

def formula(s1, s2, t1, t2):
    return [(t1*(s1+s2))**2 + (t2*(s1-s2))**2, (t1*(s1-s2))**2 + (t2*(s1+s2))**2,
            (s1*(t1+t2))**2 + (s2*(t1-t2))**2, (s1*(t1-t2))**2 + (s2*(t1+t2))**2]

def degenerate(r, s, p, q):
    # tau or sigma at an angle multiple of pi/4 (s = 0, r = 0, r = +-s; same for sigma) or t1 t2 s1 s2 = 0
    return s == 0 or r == 0 or abs(r) == abs(s) or q == 0 or p == 0 or abs(p) == abs(q)

def run(files):
    t0 = time.time(); cnt = 0; hist = [0]*5; hits = []; degen = 0; pat = {}
    for fn in files:
        for v in json.load(open(fn)):
            (r, s), (p, q) = v['tau'], v['sigma']; cnt += 1
            if degenerate(r, s, p, q): degen += 1; continue
            Ns, (s1, s2, t1, t2) = corners(r, s, p, q)
            assert Ns == formula(s1, s2, t1, t2)
            k = tuple(issq(n) for n in Ns); hist[sum(k)] += 1
            if sum(k) >= 1: pat[k] = pat.get(k, 0) + 1
            if all(k): hits.append((r, s, p, q))
    return cnt, degen, hist, pat, hits, time.time() - t0

if __name__ == '__main__':
    # controls: a degenerate pair (sigma real) is a W-point; the brief's sanity pair is not
    Ns, _ = corners(2, 1, 3, 0); print('control degenerate (2+i, 3):', [issq(n) for n in Ns])
    Ns, _ = corners(2, 1, 3, 2); print('control (2+i, 3+2i):', [issq(n) for n in Ns])
    cnt, degen, hist, pat, hits, dt = run(sys.argv[1:])
    print('pairs', cnt, 'degenerate', degen, 'hist #corners square 0..4', hist, 'patterns', pat, 'W-points', hits, '%.1fs' % dt)
