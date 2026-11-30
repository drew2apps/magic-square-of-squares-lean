#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.  The Z/2 leaves with PARI bound 0 in X9's (2752,825) sextic
records: their quadratic field; own Q(sqrt 2) descent when the field is Q(sqrt 2)."""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[1]
import json, sympy as sp
import descent_sqrt2 as Q2
import cypari2
pari = cypari2.Pari()
x = sp.symbols('x')
for l in open(str(_I16A_ROOT)+'/experiments/research-pairing/x9_plain_descent_routes/sextic_wide22.jsonl'):
    r = json.loads(l)
    if tuple(r['pair']) != (2752, 825): continue
    for mbr in r['members']:
        if mbr['rank'] != [0, 0, 0] or mbr['full2']: continue
        E = pari.ellinit([int(c) for c in mbr['a']]); Em = pari.ellminimalmodel(E)
        b2, b4, b6 = int(Em[5]), int(Em[6]), int(Em[7])
        P = sp.Poly(x**3 + b2*x**2 + 8*b4*x + 16*b6, x)   # y^2 = this, isomorphic (x -> 4x + ..)
        rts = [int(t) for t in P.ground_roots() if t.is_Integer]
        assert len(rts) == 1
        e1 = rts[0]; q, rem = sp.div(P, sp.Poly(x - e1, x)); g2, g1, g0 = [int(c) for c in q.all_coeffs()]
        dg = g1*g1 - 4*g0
        core = int(pari.core(dg))
        print(r['sextic'], r['quotient'], 'twist', r['twist'], ': leaf disc core', core, sp.factorint(dg))
        if core == 2:
            res = Q2.selmer(e1, g1, g0, seed=2752)
            print('   own Q x Q(sqrt 2) descent: dim Sel^2 =', res['dim'], ' bound', res['dim'] - 1, ' S =', res['S'])
