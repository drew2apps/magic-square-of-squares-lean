#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.

Review z46, item 2: rank 0 of the certified curves by own exact 2-descents (descent.py), with PARI ellrank only
as a printed comparison.
  (991,263): y^2 = x (x - 42978642333)(x + 43697445792): full 2-descent by local images (dim Sel^2 claimed 2),
             and the three 2-isogeny descents (bounds claimed 2, 4, 2).
  (719,161): y^2 = x (x^2 - 179676 x + 408405464644): 2-isogeny descent (bound claimed 0); X9's Sel^phi lists.
  (809,409): the full-2-torsion member y^2 = x (x - 2141461832)(x + 2659221832) (dim Sel^2 claimed 4) and every
             2-isogeny edge (claimed 2).  The bound 0 there is on a Z/2 leaf; not by our tools (no Q(sqrt 2) descent).
Also: E(Q)_tors and the minimal model of each (PARI), and the factorisations used.
"""
import json, sys, time
import descent as D
import cypari2
pari = cypari2.Pari()
pari.allocatemem(2*10**9)

def ellrank(ai):
    E = pari.ellinit(ai)
    r, R, s, pts = pari.ellrank(E)
    return int(r), int(R), int(s)

def isog_bound(a, b):
    s1, x1 = D.isogeny_selmer(a, b)
    s2, x2 = D.isogeny_selmer(-2*a, a*a - 4*b)
    return s1, s2, x1, x2, (len(s1)*len(s2)).bit_length() - 1 - 2

def shift_to(e, ai_e):
    """y^2 = (x - e1)(x - e2)(x - e3) moved so that ei is at 0: x(x^2 + a x + b)."""
    pass

def isog_edges_full(e2, e3):
    """the three 2-isogeny descents of y^2 = x(x - e2)(x - e3): put each root at 0."""
    out = []
    roots = [0, e2, e3]
    for i in range(3):
        r0 = roots[i]; o = [x - r0 for j, x in enumerate(roots) if j != i]
        a = -(o[0] + o[1]); b = o[0]*o[1]
        s1, s2, x1, x2, bd = isog_bound(a, b)
        out.append(dict(root=r0, a=a, b=b, sel_phi=s1, sel_phihat=s2, bound=bd))
    return out

def main():
    res = {}
    t0 = time.time()
    # (991,263)
    e2, e3 = 42978642333, -43697445792
    print('(991,263) curve y^2 = x(x - %d)(x - (%d))' % (e2, e3))
    for N in (e2, e3, e2 - e3):
        print('   factor', N, pari.factor(N))
    F = D.full_selmer(0, e2, e3, seed=991)
    print('   own full 2-descent: S =', F['S'], ' dim Sel^2 =', F['dim'], ' Sel =', F['sel'])
    tors = D.torsion_images(0, e2, e3)
    def sqf(x):
        from fractions import Fraction as Fr
        x = Fr(x); n = x.numerator*x.denominator; sg = -1 if n < 0 else 1; n = abs(n); o = 1
        for p in D.primes_of(n):
            if D.vp(n, p) % 2: o *= p
        return sg*o
    ti = sorted(set((sqf(a), sqf(b)) for a, b in tors))
    print('   images of E(Q)[2]:', ti, ' equal to Sel:', ti == F['sel'])
    edges = isog_edges_full(e2, e3)
    for ed in edges:
        print('   2-isogeny with kernel at x = %d: |Sel^phi| = %d, |Sel^phihat| = %d, bound %d' %
              (ed['root'], len(ed['sel_phi']), len(ed['sel_phihat']), ed['bound']))
    print('   PARI ellrank [r, R, s] =', ellrank([0, -(e2 + e3), 0, e2*e3, 0]),
          ' torsion', pari.elltors(pari.ellinit([0, -(e2 + e3), 0, e2*e3, 0]))[1])
    res['991'] = dict(full=F, edges=edges, tors_images=ti)
    print('   (%.0f s)' % (time.time() - t0))
    # (719,161)
    a, b = -179676, 408405464644
    print('\n(719,161) curve y^2 = x(x^2 + (%d) x + %d)' % (a, b))
    print('   factor b', pari.factor(b), ' a^2 - 4b', pari.factor(a*a - 4*b))
    s1, s2, x1, x2, bd = isog_bound(a, b)
    print('   own Sel^phi(E)  =', s1)
    print('   own Sel^phi(E\') =', s2)
    print('   bound = log2(%d*%d) - 2 = %d' % (len(s1), len(s2), bd))
    from collections import Counter
    print('   excluded by place (E):', dict(Counter(x1.values())), ' (E\'):', dict(Counter(x2.values())))
    print('   PARI ellrank E', ellrank([0, a, 0, b, 0]), " E'", ellrank([0, -2*a, 0, a*a - 4*b, 0]),
          ' torsion', pari.elltors(pari.ellinit([0, a, 0, b, 0]))[1])
    res['719'] = dict(sel_E=s1, sel_Ep=s2, excl_E={str(k): v for k, v in x1.items()},
                      excl_Ep={str(k): v for k, v in x2.items()}, bound=bd)
    # (809,409)
    e2, e3 = 2141461832, -2659221832
    print('\n(809,409) full-2-torsion member y^2 = x(x - %d)(x - (%d))' % (e2, e3))
    F = D.full_selmer(0, e2, e3, seed=809)
    print('   own full 2-descent: dim Sel^2 =', F['dim'])
    edges = isog_edges_full(e2, e3)
    for ed in edges:
        print('   2-isogeny kernel x = %d: bound %d' % (ed['root'], ed['bound']))
    print('   PARI ellrank', ellrank([0, -(e2 + e3), 0, e2*e3, 0]))
    res['809'] = dict(dim=F['dim'], edges=[(ed['root'], ed['bound']) for ed in edges])
    json.dump(res, open('rank0_out.json', 'w'), indent=1, default=str)
    print('\nrank0 done (%.0f s)' % (time.time() - t0))

if __name__ == '__main__':
    main()
