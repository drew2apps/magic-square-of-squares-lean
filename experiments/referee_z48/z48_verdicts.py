"""Written by an AI model (z48), not read by a person.

z48_verdicts.py (functions of z48_tables.py): an independent, exact check of every exclusion in the configuration files that lg_sieve.c reads
(weak_form_tau/lg_sieve_cfg/prodA.cfg, prodB.cfg).  For every table prime 11 <= p <= 1153 and every residue
r = m/n in P^1(F_p) it decides, from (m, n) modulo p only, whether tau+ = (2,1,1,7) passes at p:

  For each point P of P^1(F_p) take the 8 (p = 1 mod 4) or 4 (p = 3 mod 4) component values mod p.
  p = 1 mod 4: P is dead if two non-zero values d_j*g_j^(+-)(P) have different Legendre symbols; P passes if it is
    not dead and at most one value is 0 (the zero component has a simple root in the residue disc of P, since no
    component is identically 0 mod p, and takes every square class there; the others are units of fixed class).
  p = 3 mod 4: P is dead if some non-zero norm is a non-square; passes if all four norms are non-zero squares.
  Otherwise P is undecided.  Residue verdict: PASS if some point passes, FAIL if every point is dead, else UNDEC.
  A FAIL or PASS verdict depends only on (m, n) mod p, so it holds for every valuation of the bad factor.
(This is the depth-1 level of z48_local.passes; agreement with it is checked on random lifts below.)

Then: every 0 entry of a TEST table, and every residue left out of a wheel slot (13, 17, 29, 37, 41, 61), must be FAIL,
except the two residues r with r^2 + 1 = 0 mod 13 (13 | m^2 + n^2), treated by z48_13.py.
tau- is not run separately: z48_local checks LL-S (tau+ and tau- agree) on random cases.
"""
import os as _os, sys as _sys
from pathlib import Path as _P
_HERE = _P(__file__).resolve().parent
_REPO = _P(_os.environ.get('MSS_REPO') or _HERE.parents[1])   # reviews/referee_z48/ -> repository root
_sys.path.insert(0, str(_HERE))
import sys, random, time
import numpy as np
from z48_local import TAUP

def primes(N):
    s = np.ones(N + 1, bool); s[:2] = False
    for i in range(2, int(N**0.5) + 1):
        if s[i]: s[i*i::i] = False
    return [int(x) for x in np.nonzero(s)[0]]

def legtab(p):
    t = -np.ones(p, np.int8)
    for x in range(1, p): t[x*x % p] = 1
    t[0] = 0
    return t

def iota(p):
    for g in range(2, p):
        x = pow(g, (p - 1)//4, p)
        if x*x % p == p - 1: return x

def verdicts(p, d=TAUP):
    """array of 'P','F','U' for r = 0..p-1 and r = p (n = 0)."""
    R = np.arange(p + 1, dtype=np.int64)
    mm = np.where(R < p, R, 1).reshape(-1, 1); nn = np.where(R < p, 1, 0).reshape(-1, 1)
    T = np.arange(p + 1, dtype=np.int64)
    uu = np.where(T < p, T, 1).reshape(1, -1); vv = np.where(T < p, 1, 0).reshape(1, -1)
    # (u-coefficient, v-coefficient) as (re, im) pairs, from the definition of the forms
    forms = [((0, nn), (mm, 0)), ((0, -mm), (nn, 0)),
             ((mm + nn, mm - nn), (-(mm + nn), mm - nn)), ((mm - nn, mm + nn), (-(mm - nn), mm + nn))]
    L = legtab(p)
    if p % 4 == 1:
        io = iota(p); npos = np.zeros((p + 1, p + 1), np.int32); nneg = npos.copy(); nz = npos.copy()
        for ((ar, ai), (br, bi)), dj in zip(forms, d):
            for s in (1, -1):
                A = (ar + s*io*ai) % p; B = (br + s*io*bi) % p
                A = np.broadcast_to(A, (p + 1, 1)); B = np.broadcast_to(B, (p + 1, 1))
                assert not ((A % p == 0) & (B % p == 0)).any()
                val = (dj * (A*uu + B*vv)) % p
                ch = L[val]
                npos += ch == 1; nneg += ch == -1; nz += ch == 0
        dead = (npos > 0) & (nneg > 0)
        ok = ~dead & (nz <= 1)
    else:
        dead = np.zeros((p + 1, p + 1), bool); allsq = np.ones((p + 1, p + 1), bool)
        for ((ar, ai), (br, bi)), dj in zip(forms, d):
            re = (ar*uu + br*vv) % p; im = (ai*uu + bi*vv) % p
            re = np.broadcast_to(re, (p + 1, p + 1)); im = np.broadcast_to(im, (p + 1, p + 1))
            nr = (re*re + im*im) % p; ch = L[nr]
            dead |= ch == -1; allsq &= ch == 1
        ok = ~dead & allsq
    out = np.full(p + 1, 'U')
    out[ok.any(axis=1)] = 'P'
    out[dead.all(axis=1)] = 'F'
    return out

