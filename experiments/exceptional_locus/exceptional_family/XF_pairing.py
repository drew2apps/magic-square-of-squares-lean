"""Written by an AI model, not read by a person.

XF_pairing.py -- tests of Theorems XF-3, XF-4 of EXCEPTIONAL_FAMILY.md (sub-agent `exc`, 29 November 2026).

Normalisation: r odd > 0, s even (either sign), gcd(r, s) = 1, a = r^2 - 2rs - s^2, b = r^2 + 2rs - s^2
(both = 1 mod 8 as signed integers), k = r^2 + s^2.  Curve E(a, b): y^2 = x (x + b^2)(x - a^2).
Hypotheses of XF-3/XF-4: p = |a| is prime, k is prime, every prime dividing b is = 7 mod 8.
Claim: if a = 9 mod 16, Sel^2 = E[2] (rank 0).  If a = 1 mod 16, dim Sel^2 = 4 and
   <(1,k,k), (p,1,p)> = t_2 * t_p * prod_q t_q,
   t_2 = -1 iff (4 | s and a < 0);  t_p = +1 iff p = 1 or 15 mod 32;
   t_q = -1 iff v_q(b) is odd, (k/q) = -1 and (p/q) = -1;       rank 0 if the product is -1.

Part A: the factor at 2 for s = 2 mod 4, a = 15 mod 16 in absolute value (a < 0): the Hilbert symbol
        (L_1 L_3, -1)_2 at the point x = 1/4 of the 2-covering, evaluated for every residue class of (r, s) modulo 2^8
        with PARI 2-adic numbers of tracked precision; a class counts as decided when, for at least one choice of the
        signs of u_2, u_3, both forms are known to 3 significant bits (the symbol does not depend on the signs, T2),
        and all decided sign choices agree.
Part B: the claim against PARI ellrank (which uses its own Cassels pairing) for all (r, s) with r, |s| < RMAX.
Part C: the claim against the repository's engine explore3/cassels.py (Cassels' formula with points found by
        qfsolve; independent of the points used in the proof) on the first NENG cases with a = 1 mod 16.
Part D: for prime |b|: (k/|b|) = +1 iff 4 | s, so the law reads: k = 1 mod 8: pairing -1 iff p = 15, 17 mod 32;
        k = 5 mod 8: pairing = t_p * (p/q).  Also the Jacobi symbol (|a|/|b|) = (-1/r) sgn(a)^[s<0] of XF-2.
Run from the repository root:  python3 -I experiments/exceptional_locus/exceptional_family/XF_pairing.py
Uses cypari2, sympy, mpmath (through the engine); no Sage.  Printed facts do not depend on PARI's points.
"""
import sys, time, random, pathlib
from math import gcd
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / 'local_laws_and_pairings' / 'explore3'))
from cassels import cassels, pari          # the repository's engine (it sets the PARI stack)
from sympy import factorint, jacobi_symbol
print("Written by an AI model, not read by a person.")
RMAX = 300; NENG = 250

def leg(a, p): return 1 if pow(a % p, (p - 1)//2, p) == 1 else -1
def closed(r, s):
    a = r*r - 2*r*s - s*s; b = r*r + 2*r*s - s*s; k = r*r + s*s; p = abs(a)
    t = -1 if (s % 4 == 0 and a < 0) else 1
    if p % 32 not in (1, 15): t = -t
    for q, e in factorint(abs(b)).items():
        if e % 2 and leg(k, q) == -1 and leg(p, q) == -1: t = -t
    return t

ok = True; t0 = time.time()
# Part A
N = 8; classes = 0; decided = 0; minus = 0
for r0 in range(1, 2**N, 2):
    for s0 in range(2, 2**N, 4):
        a0 = r0*r0 - 2*r0*s0 - s0*s0
        if a0 % 16 != 1: continue
        classes += 1
        r = pari('%d+O(2^%d)' % (r0, N)); s = pari('%d+O(2^%d)' % (s0, N))
        a = r*r - 2*r*s - s*s; b = r*r + 2*r*s - s*s; k = r*r + s*s
        vals = set()
        for s2 in (1, -1):
            for s3 in (1, -1):
                U2 = s2*pari.sqrt((1 + 4*b*b)/k); U3 = s3*pari.sqrt((1 - 4*a*a)/k)
                L1 = (2*k + 1)*U2 - (2*k - 1)*U3 - 8*k; L3 = r - k*U2 + 2*b*s
                if all(int(pari.padicprec(L, 2)) - int(pari.valuation(L, 2)) >= 3 for L in (L1, L3)):
                    vals.add(int(pari.hilbert(L1, -1, 2))*int(pari.hilbert(L3, -1, 2)))
        if len(vals) == 1:
            decided += 1
            if vals != {1}: minus += 1
        elif len(vals) == 2: minus += 10**6          # two sign choices decided differently: would contradict local constancy
print('A: classes (r, s) mod 2^%d with r odd, s = 2 mod 4, a = 1 mod 16: %d; symbol decided by the class: %d; equal to -1: %d'
      % (N, classes, decided, minus))
ok &= decided == classes and minus == 0
# Parts B, C, D
rng = random.Random(20261129)
cases = []
for r in range(1, RMAX, 2):
    for s in range(-RMAX, RMAX, 2):
        if s == 0 or gcd(r, s) != 1: continue
        a = r*r - 2*r*s - s*s; b = r*r + 2*r*s - s*s; k = r*r + s*s; p = abs(a)
        if p == 1 or not pari.isprime(p) or not pari.isprime(k): continue
        fb = factorint(abs(b))
        if any(q % 8 != 7 for q in fb): continue
        cases.append((r, s, a, b, k, p, fb))
st = {'min': 0, 'min_bad': 0, 'four': 0, 'four_bad': 0, 'eps-1': 0, 'eps+1': 0, 'eps+1 with 2 points found': 0}
tri = {'triples': 0, 'bad': 0, 'D_bad': 0}; eng = 0; eng_bad = 0; nprimes = {}; jac = 0; jac_bad = 0
for (r, s, a, b, k, p, fb) in cases:
    E = pari.ellinit([0, b*b - a*a, 0, -a*a*b*b, 0]); R = pari.ellrank(E); lo, hi, sh = int(R[0]), int(R[1]), int(R[2])
    w = len(fb); nprimes[w] = nprimes.get(w, 0) + 1
    isT = (w == 1 and sum(fb.values()) == 1)
    if abs(b) > 1:
        jac += 1
        if jacobi_symbol(p, abs(b)) != (1 if r % 4 == 1 else -1)*(-1 if (s < 0 and a < 0) else 1): jac_bad += 1
    if isT: tri['triples'] += 1
    if a % 16 == 9:
        st['min'] += 1
        if (hi, sh) != (0, 0): st['min_bad'] += 1; tri['bad'] += isT
        continue
    st['four'] += 1; e = closed(r, s)
    good = (hi + sh == 2) and ((sh == 2) == (e == -1))
    if not good: st['four_bad'] += 1; tri['bad'] += isT
    st['eps-1' if e == -1 else 'eps+1'] += 1
    if e == 1 and lo == 2: st['eps+1 with 2 points found'] += 1
    if isT:
        q = abs(b)
        if (leg(k, q) == 1) != (s % 4 == 0): tri['D_bad'] += 1
        e2 = (-1 if p % 32 in (15, 17) else 1) if k % 8 == 1 else (1 if p % 32 in (1, 15) else -1)*leg(p, q)
        if e2 != e: tri['D_bad'] += 1
    if eng < NENG:
        val, info = cassels((0, -b*b, a*a), (1, k, k), (p, 1, p), seed=rng.randrange(10**6))
        eng += 1
        if val != e: eng_bad += 1
print('B: cases with |a| prime, k prime, all primes of b = 7 mod 8, r and |s| < %d: %d (number of primes of b: %s)'
      % (RMAX, len(cases), sorted(nprimes.items())))
print('B: a = 9 mod 16: %d cases; PARI (R, s) different from (0, 0): %d' % (st['min'], st['min_bad']))
print('B: a = 1 mod 16: %d cases; PARI R + s != 2 or (s = 2) != (closed form = -1): %d' % (st['four'], st['four_bad']))
print('B: closed form -1 (rank 0): %d; closed form +1 (no conclusion): %d, of which PARI found two independent points: %d'
      % (st['eps-1'], st['eps+1'], st['eps+1 with 2 points found']))
print('B: prime triples (|b| prime) among the cases: %d; disagreements with PARI: %d' % (tri['triples'], tri['bad']))
print('C: engine explore3/cassels.py on the first %d cases with a = 1 mod 16: disagreements with the closed form: %d' % (eng, eng_bad))
print('D: prime triples, the form of the law in p, q, k: failures %d' % tri['D_bad'])
print('D: Jacobi (|a|/|b|) = (-1/r) * sgn(a)^[s<0] (XF-2): %d cases, failures %d' % (jac, jac_bad))
ok &= jac_bad == 0
ok &= st['min_bad'] == 0 and st['four_bad'] == 0 and eng_bad == 0 and tri['D_bad'] == 0 and tri['bad'] == 0
print('run time %s' % ('under 5 minutes' if time.time() - t0 < 300 else 'over 5 minutes'))
print('# matches' if ok else '# DIFFERS')
