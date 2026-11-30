# Written by an AI model (z52), not read by a person.
"""z52: compare the survivors of L12 (l12_step3.txt) with indep_class.txt and with the boxes of the Lean certificates of
K5 (719:161) and K6 (991:263).  Exact integer arithmetic only.

L12 and indep_class.txt write a class as a Gaussian integer d_j with form_j in d_j * Q(i)*^2, for the forms
  a0 = m v + i n u,  a8 = n v + i m u,  g4 = u + i v,  gL = (m + i n) u - i (m - i n) v,  gU = (m + i n) u + i (m - i n) v.
The Lean files (CoverDescent.lean, CensusLocalStep5.lean) write a class as a positive integer c with c * P_j a Gaussian
square, for P0 = (m v, n u), P8 = (n v, m u), P4 = (u, v), PL = ((m+n)(u-v), (m-n)(u+v)), PU = ((m-n)(u-v), (m+n)(u+v)).
Identities (checked below with polynomial arithmetic): P0 = a0, P8 = a8, P4 = g4, PL = (1+i) conj(gL), PU = (1+i) gU.
So the Lean class of a tuple is: c0 = rep(d0), c8 = rep(d8), c4 = rep(d4), cL = rep((1+i) conj(dL)), cU = rep((1+i) dU),
where rep(z) is the positive squarefree integer in the class of z (z of square norm)."""
import re, sys
from math import isqrt, gcd
from sympy import symbols, expand, I as sI, factorint

def gm(a, b): return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])
def cj(a): return (a[0], -a[1])

def is_gsq(z):
    x, y = z
    if z == (0, 0): return True
    N = x*x + y*y; r = isqrt(N)
    if r*r != N: return False
    for s in (1, -1):
        # a^2 - b^2 = x, 2ab = y, a^2 + b^2 = s*r? (a^2 + b^2 = |z| = r)
        if (x + r) % 2: return False
        a2 = (x + r)//2; b2 = (r - x)//2
        a = isqrt(a2); b = isqrt(b2)
        if a*a != a2 or b*b != b2: return False
        for sb in (1, -1):
            if 2*a*(sb*b) == y: return True
        return False

def rep(z):
    """positive squarefree c with c*z a Gaussian square (z of square norm)."""
    x, y = z; N = x*x + y*y
    assert isqrt(N)**2 == N, ('norm not a square', z)
    # candidates: squarefree divisors of 2*N's prime support
    ps = sorted(set(factorint(2*N)) | {2})
    cands = [1]
    for p in ps: cands += [c*p for c in cands]
    hits = [c for c in sorted(cands) if is_gsq((c*x, c*y))]
    assert len(hits) == 1, (z, hits)
    return hits[0]

def check_identities():
    m, n, u, v = symbols('m n u v')
    a0 = m*v + sI*n*u; a8 = n*v + sI*m*u; g4 = u + sI*v
    gL = (m + sI*n)*u - sI*(m - sI*n)*v; gU = (m + sI*n)*u + sI*(m - sI*n)*v
    conj = lambda e: e.subs(sI, -sI)
    PL = (m+n)*(u-v) + sI*(m-n)*(u+v); PU = (m-n)*(u-v) + sI*(m+n)*(u+v)
    assert expand(PL - (1 + sI)*conj(gL)) == 0
    assert expand(PU - (1 + sI)*gU) == 0
    return True

def parse_gauss(s):
    s = s.replace(' ', '')
    m = re.fullmatch(r'([+-]?\d+)([+-]\d+)i', s)
    if m: return (int(m.group(1)), int(m.group(2)))
    m = re.fullmatch(r'([+-]?\d*)i', s)
    if m:
        c = m.group(1); return (0, int(c) if c not in ('', '+', '-') else int(c + '1'))
    return (int(s), 0)

def l12_survivors(path):
    out = {}; cur = None
    for line in open(path):
        mm = re.match(r'ratio \((\d+),(\d+)\)', line)
        if mm: cur = (int(mm.group(1)), int(mm.group(2))); out[cur] = []
        mm = re.match(r'\s+tau(0|inf)\s.*= \((.*)\)\s+survives', line)
        if mm: out[cur].append(tuple(parse_gauss(x) for x in mm.group(2).split(',')))
        mm = re.match(r'\s+survivors other than tau0, tauinf: (\d+)', line)
        if mm: assert mm.group(1) == '0'
    return out

def indep_survivors(path, ratios):
    out = {}; cur = None; take = False
    for line in open(path):
        mm = re.match(r'ratio (\d+),(\d+)\s', line)
        if mm: cur = (int(mm.group(1)), int(mm.group(2))); take = False; continue
        if cur in ratios and re.match(r'\s+tuples left: (\d+)', line):
            out[cur] = []; take = True; continue
        if take:
            mm = re.match(r'\s+\((.*)\)\s+quartic classes', line)
            if mm: out[cur].append(tuple(parse_gauss(x) for x in mm.group(1).split(','))); continue
            take = False
    return out

def lean_of(t):
    d0, d8, d4, dL, dU = t
    return (rep(d0), rep(d8), rep(d4), rep(gm((1, 1), cj(dL))), rep(gm((1, 1), dU)))

def lean_point(m, n, u, v):
    P0 = (m*v, n*u); P8 = (n*v, m*u); P4 = (u, v)
    PL = ((m+n)*(u-v), (m-n)*(u+v)); PU = ((m-n)*(u-v), (m+n)*(u+v))
    return tuple(rep(z) for z in (P0, P8, P4, PL, PU))

def main():
    l12, indep = sys.argv[1], sys.argv[2]
    check_identities(); print('identities PL = (1+i) conj(gL), PU = (1+i) gU: ok (sympy expand)')
    A = l12_survivors(l12)
    B = indep_survivors(indep, set(A))
    LEAN = {(719, 161): {(719, 161, 2, 1, 2), (322, 1438, 1, 1, 2)},      # K5 gen_cert5.txt / CensusLocalStep5At719.lean docstring
            (991, 263): {(991, 263, 2, 2, 1), (526, 1982, 1, 2, 1)}}      # K6 CensusLocalStep5At991.lean docstring, K5 gen_cert5.txt
    ok = True
    for r in sorted(A):
        a = set(A[r]); b = set(B.get(r, []))
        same = a == b and len(a) == 2
        print('ratio %s: L12 survivors %s; indep_class survivors %s; equal: %s' % (r, sorted(a), sorted(b), same))
        ok &= same
        la = {lean_of(t) for t in a}
        pts = {lean_point(r[0], r[1], 0, 1), lean_point(r[0], r[1], 1, 0)}
        print('  L12 survivors in the Lean encoding: %s; Lean classes of the points (0,1), (1,0): %s; equal: %s' % (sorted(la), sorted(pts), la == pts))
        ok &= la == pts
        if r in LEAN:
            print('  Lean certificate boxes: %s; equal to L12 mapped: %s' % (sorted(LEAN[r]), la == LEAN[r]))
            ok &= la == LEAN[r]
    print('ALL EQUAL' if ok else 'DIFFERENCE')
    sys.exit(0 if ok else 1)

if __name__ == '__main__':
    main()
