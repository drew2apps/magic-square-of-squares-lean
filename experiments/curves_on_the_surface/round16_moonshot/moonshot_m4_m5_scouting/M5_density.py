"""Written by an AI model, not read by a person.

M5_density.py -- lane M5, first computation: the proportion of square-type ratios closed by each route, in windows
of m, to m = 30000 (criteria only; no curve is computed, nothing is added to the census).

For a square-type ratio (normalised r odd > 0, s even of either sign; a = r^2-2rs-s^2, b = r^2+2rs-s^2,
k = r^2+s^2; the two (r, s), (r, -s) of a ratio give the Frey curve E(a, b) and its twist E(b, a)):
  par    : the Legendre matrix M of exceptional_family XF-1 has even size for E(a,b) or for E(b,a)
           (by XF-1 Corollary 4 = root number +1, given the 2-parity theorem): a NECESSARY condition for any
           rank-0 proof on E_b or its twist;   par2: even size for both;   par0: for neither
  r0     : M invertible for one of the two curves (rank 0 by 2-descent; XF-1 = X8's Theorem B)
  r0p    : r0, or the pairing law XF-4 (|a| and k prime, the primes of b all 7 mod 8) gives rank 0
  A      : Theorem E leaves the single class (good_prime_mechanism/theorem_e.cand)       -> route U  = A and r0
  Ap     : Theorem G (pairing_conjecture/famlib.crit_side) leaves the single class       -> route U' = Ap and r0
  S3     : the class law of exceptional_family XF-8 (re-implemented here from its text)  -> route XF-8 = S3 and r0p
  any    : (A or Ap or S3) and r0p     (all routes together, the pairing law used with every class step)
All "closed" counts are conditional on what the three routes depend on (step (C) = X8's R3, Theorems E and G,
the quoted pairing formula); see the reports of those folders.  Checks against the recorded counts: 5,356 ratios,
r0 = 2,030, r0p = 2,153, U = 1,162, U' = 1,695, S3 = 3,436, XF-8 = 1,331, U' or XF-8 = 1,774, any = 1,838.
Twice-square ratios: the partner (m+n, m-n) of a square-type ratio is closed with it; counted for m+n <= 30000.

Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m4_m5_scouting/M5_density.py
sympy only.  About 2 minutes.  Not done: m > 30000; the routes through the other quartics of the case split.
"""
import sys, pathlib
from math import gcd, isqrt
from itertools import product
HERE = pathlib.Path(__file__).resolve().parent
RP = HERE.parent
sys.path.insert(0, str(RP / 'pairing_conjecture')); sys.path.insert(0, str(RP / 'good_prime_mechanism'))
import famlib as FL, theorem_e as TE
from sympy import factorint, isprime
print('Written by an AI model, not read by a person.')
MMAX = 30000; W = 5000

def leg(a, p): return 1 if pow(a % p, (p - 1)//2, p) == 1 else -1
def iota(l): return next(x for x in range(2, l) if (x*x + 1) % l == 0)
def eps(l): return leg(1 + iota(l), l)
def S3(m, n, k):
    P1 = [l for l in sorted(factorint(m*n)) if l % 8 in (1, 7)]
    Q = sorted(factorint(k)) + [p for p in sorted(factorint(m*m - n*n)) if p % 8 == 1]
    for asg in product((0, 1, 2), repeat=len(P1)):
        if not any(asg): continue
        D0 = D8 = 1
        for l, x in zip(P1, asg):
            if x == 1: D0 *= l
            if x == 2: D8 *= l
        if any(leg(D0*D8, p) == -1 for p in Q): continue
        good = True
        for l, x in zip(P1, asg):
            if l % 8 != 1 or x == 0: continue
            c = n if m % l == 0 else m
            if leg(D8 if x == 1 else D0, l) != eps(l)*leg(c, l): good = False; break
        if good: return False
    return True
def matrix(al, be, k):
    A = sorted(factorint(abs(al))); B = [q for q in sorted(factorint(abs(be))) if q % 8 == 1]; K = sorted(factorint(k))
    P = [(0, p) for p in A] + [(1, q) for q in B] + [(2, l) for l in K]
    nn = len(P); M = [[(1 - leg(pj, pi))//2 if ti != tj else 0 for (tj, pj) in P] for (ti, pi) in P]; rk = 0
    for c in range(nn):
        piv = next((i for i in range(rk, nn) if M[i][c]), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(nn):
            if i != rk and M[i][c]: M[i] = [x ^ y for x, y in zip(M[i], M[rk])]
        rk += 1
    return nn, nn - rk
def pairing(r, s, a, b, k, fb):
    p = abs(a); t = -1 if (s % 4 == 0 and a < 0) else 1
    if p % 32 not in (1, 15): t = -t
    for q, e in fb.items():
        if e % 2 and leg(k, q) == -1 and leg(p, q) == -1: t = -t
    return t

D = {}
R = isqrt(2*MMAX) + 2
for r in range(1, R, 2):
    for s in range(-R - (R % 2), R, 2):
        if s == 0 or gcd(r, s) != 1: continue
        a = r*r - 2*r*s - s*s; b = r*r + 2*r*s - s*s; k = r*r + s*s
        m = (abs(a) + abs(b))//2; n = abs(abs(b) - abs(a))//2
        if m > MMAX: continue
        size, cork = matrix(a, b, k)
        z = cork == 0; zp = z
        if not z and abs(a) > 1 and isprime(abs(a)) and isprime(k):
            fb = factorint(abs(b))
            if all(q % 8 == 7 for q in fb): zp = (a % 16 == 9) or pairing(r, s, a, b, k, fb) == -1
        d = D.setdefault((m, n), dict(even=0, r0=False, r0p=False, cor=[]))
        d['even'] += (size % 2 == 0); d['r0'] |= z; d['r0p'] |= zp; d['cor'].append(cork)
for (m, n), d in D.items():
    k = isqrt(m*m + n*n); deg = TE.sqf(2*m*n)
    d['A'] = TE.cand(m, n) == [deg]
    d['Ap'] = FL.crit_side(m, n)[2] == [deg]
    d['S3'] = S3(m, n, k)
    d['U'] = d['A'] and d['r0']; d['Up'] = d['Ap'] and d['r0']; d['X'] = d['S3'] and d['r0p']
    d['UpX'] = d['Up'] or d['X']
    d['step'] = d['A'] or d['Ap'] or d['S3']
    d['any'] = d['step'] and d['r0p']
N = len(D)
tot = {key: sum(1 for d in D.values() if d[key]) for key in ('r0', 'r0p', 'A', 'Ap', 'S3', 'U', 'Up', 'X', 'UpX', 'step', 'any')}
print('square-type ratios with m <= %d: %d' % (MMAX, N))
print('totals: %s' % (tot,))
exp = dict(r0=2030, r0p=2153, U=1162, Up=1695, S3=3436, X=1331, UpX=1774, any=1838)
ok = N == 5356 and all(tot[key] == v for key, v in exp.items())
print('recorded counts reproduced (5356; %s): %s' % (exp, ok))
par = [sum(1 for d in D.values() if d['even'] == j) for j in (0, 1, 2)]
print('parity: both curves odd %d (%.3f), exactly one even %d (%.3f), both even %d (%.3f)   [heuristic limit 1/4, 1/2, 1/4]'
      % (par[0], par[0]/N, par[1], par[1]/N, par[2], par[2]/N))
print('rank 0 never claimed where both are odd: %s' % (not any(d['r0p'] and d['even'] == 0 for d in D.values())))
ok = ok and not any(d['r0p'] and d['even'] == 0 for d in D.values())
print('windows of m (width %d): n = ratios; columns are proportions of the n ratios of the window' % W)
print('  window          n   par>=1   r0     r0p    step   U      U\'     XF-8   any    any/par>=1  any/r0p')
for lo in range(0, MMAX, W):
    X = [d for (m, n), d in D.items() if lo < m <= lo + W]; c = len(X)
    f = lambda key: sum(1 for d in X if d[key])/c
    pe = sum(1 for d in X if d['even'] >= 1)/c
    print('  (%5d,%5d] %4d   %.3f   %.3f  %.3f  %.3f  %.3f  %.3f  %.3f  %.3f  %.3f       %.3f'
          % (lo, lo + W, c, pe, f('r0'), f('r0p'), f('step'), f('U'), f('Up'), f('X'), f('any'), f('any')/pe, f('any')/f('r0p')))
print('cumulative: m <= M: n, proportion closed by all routes together')
for Mx in (1000, 3000, 5000, 10000, 15000, 20000, 25000, 30000):
    X = [d for (m, n), d in D.items() if m <= Mx]
    print('  M = %5d: n = %4d, any = %4d (%.3f), U\' or XF-8 = %4d (%.3f), U = %4d (%.3f)'
          % (Mx, len(X), sum(d['any'] for d in X), sum(d['any'] for d in X)/len(X), sum(d['UpX'] for d in X), sum(d['UpX'] for d in X)/len(X),
             sum(d['U'] for d in X), sum(d['U'] for d in X)/len(X)))
# number of primes: the proportion closed against omega(a b k)
print('by number of distinct primes of a*b*k: n, par>=1, r0p, any (proportions)')
byw = {}
for (m, n), d in D.items():
    w = len(factorint((m - n)*(m + n)*isqrt(m*m + n*n))); byw.setdefault(w, []).append(d)
for w in sorted(byw):
    X = byw[w]; c = len(X)
    print('  omega = %d: n = %4d, par>=1 %.3f, r0p %.3f, any %.3f' % (w, c, sum(1 for d in X if d['even'] >= 1)/c, sum(d['r0p'] for d in X)/c, sum(d['any'] for d in X)/c))
# the minimum over the two curves of corank M: a lower bound for dim Sel^2 / E[2]
dist = {}
for d in D.values(): dist[min(d['cor'])] = dist.get(min(d['cor']), 0) + 1
print('min over the two curves of corank M: %s' % (sorted(dist.items()),))
# twice-square partners
tw = [(m + n, m - n, d) for (m, n), d in D.items() if m + n <= MMAX]
print('twice-square ratios with m <= %d (partners (m+n, m-n)): %d; closed with their partner (any): %d (%.3f)'
      % (MMAX, len(tw), sum(d['any'] for _, _, d in tw), sum(d['any'] for _, _, d in tw)/len(tw)))
for lo in range(0, MMAX, 2*W):
    X = [d for (M2, N2, d) in tw if lo < M2 <= lo + 2*W]
    print('  twice-square, window (%5d,%5d]: n = %4d, any %.3f' % (lo, lo + 2*W, len(X), sum(d['any'] for d in X)/len(X)))
print('# matches' if ok else '# DIFFERS')
