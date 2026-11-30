#!/usr/bin/env python3
"""X9: the models a Lean builder needs for the two Lean-ready routes: the step-5 model of the chain
(y^2 = x^3 + B x^2 + A C x + A^2 E0 from Y^2 = (tw d) Q(s), x = A/(s - r)), the certified model
(2-isogeny form y^2 = x(x^2 + a x + b) or Legendre form y^2 = x(x - e2)(x - e3)), and the changes of variables
[u, r, s, t] (PARI convention: x = u^2 x' + r, y = u^3 y' + s u^2 x' + t) from each to the common minimal model.
Written by an AI model (X9), not read by a person."""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import json, sys
from fractions import Fraction as Fr
import cypari2
sys.path.insert(0, str(_I16A_HERE))
from routes import family, weierstrass
pari = cypari2.Pari()

ROUTES = [
    ((719, 161), '+35', 322, -1, 'isog', (-179676, 408405464644)),
    ((719, 161), '+25', 322, +1, 'isog', (-179676, 408405464644)),
    ((991, 263), '1235', 263, -1, 'legendre', (42978642333, -43697445792)),
    ((991, 263), '1346', 263, -1, 'legendre', (42978642333, -43697445792)),
]
for (m, n), key, d, tw, kind, par in ROUTES:
    Q, r = family(m, n)[key]
    ai, A = weierstrass([tw * d * c for c in Q], r)
    E5 = pari.ellinit([pari(str(c)) for c in ai])
    if kind == 'isog':
        a, b = par; Ec = pari.ellinit([0, a, 0, b, 0]); cert = 'y^2 = x(x^2 + (%d) x + (%d))' % (a, b)
    else:
        e2, e3 = par; Ec = pari.ellinit([0, -(e2 + e3), 0, e2 * e3, 0]); cert = 'y^2 = x(x - (%d))(x - (%d))' % (e2, e3)
    m5 = pari.ellminimalmodel(E5); mc = pari.ellminimalmodel(Ec)
    v5 = pari('[0]'); vc = pari('[0]')
    v5 = pari.ellglobalred(E5)[1]; vc = pari.ellglobalred(Ec)[1]
    assert pari.ellchangecurve(E5, v5)[:5] == pari.ellchangecurve(Ec, vc)[:5]
    print(json.dumps(dict(ratio=[m, n], quartic=key, d=d, twist=tw, step5_model=[str(c) for c in ai],
                          s_from_x='s = %s + (%s)/x' % (r, A), certified_model=cert,
                          minimal=[str(c) for c in pari.ellchangecurve(E5, v5)[:5]],
                          change_step5_to_min=[str(c) for c in v5], change_cert_to_min=[str(c) for c in vc])))
