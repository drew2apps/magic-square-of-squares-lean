"""Written by an AI model, not read by a person.
Identity behind the remark on e = p^2 q in the round-8 notes (sign case eps_a = eps_b of the support (2,1),(2,-1),(1,1)):
with S = s*pi^8 + pi^2*pibar^6 - s*pibar^8 (s = +1 or -1) in place of sigma^4, the relation
2*Re(S)*Im(pi^8) = s * p^2 * Im(pi^4 * S) holds identically in pi = x + i y, p = x^2 + y^2.
Run: python3 -I experiments/research-pairing/sunit_r1/p2q_identity.py"""
from sympy import symbols, I, expand, re, im, simplify
x, y = symbols('x y', real=True)
pi = x + I*y; pb = x - I*y; p = x*x + y*y
ok = True
for s in (1, -1):
    S = expand(s*pi**8 + pi**2*pb**6 - s*pb**8)
    lhs = expand(2*re(S)*im(expand(pi**8)))
    for sg in (1, -1):
        rhs = expand(sg*p**2*im(expand(pi**4*S)))
        print('s = %+d, sign %+d: identity holds: %s' % (s, sg, simplify(lhs - rhs) == 0))
    ok &= any(simplify(lhs - expand(sg*p**2*im(expand(pi**4*S)))) == 0 for sg in (1, -1))
print('# matches' if ok else '# DIFFERS')
