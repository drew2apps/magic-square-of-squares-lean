# Written by an AI model (ms), not read by a person.
# Does the partner map (m,n,u,v) -> (m+n, m-n, u+v, u-v) permute the nine squared entries (up to a common factor)?
# Entries from G1_FULL_SYSTEM.md: b=(mu+nv)/2, d=(mu-nv)/2, f=(nu+mv)/2, h=(nu-mv)/2, 4a^2=n^2u^2+m^2v^2,
# 4i^2=m^2u^2+n^2v^2, 8e^2=S(u^2+v^2), 8c^2=S(u^2+v^2)-4mnuv, 8g^2=S(u^2+v^2)+4mnuv, S=m^2+n^2.
from sympy import symbols, expand, Rational, simplify
m, n, u, v = symbols('m n u v')
def entries(m, n, u, v):
    S = m**2 + n**2
    return {'b': ((m*u+n*v)/2)**2, 'd': ((m*u-n*v)/2)**2, 'f': ((n*u+m*v)/2)**2, 'h': ((n*u-m*v)/2)**2,
            'a': (n**2*u**2+m**2*v**2)/4, 'i': (m**2*u**2+n**2*v**2)/4, 'e': S*(u**2+v**2)/8,
            'c': (S*(u**2+v**2)-4*m*n*u*v)/8, 'g': (S*(u**2+v**2)+4*m*n*u*v)/8}
E0 = entries(m, n, u, v); E1 = entries(m+n, m-n, u+v, u-v)
# magic check of the formulas: rows a b c / d e f / g h i
for name, E in (("original", E0),):
    rows = [E['a']+E['b']+E['c'], E['d']+E['e']+E['f'], E['g']+E['h']+E['i']]
    print(name, "rows equal:", [simplify(r - rows[0]) == 0 for r in rows], " col1:", simplify(E['a']+E['d']+E['g']-rows[0]) == 0,
          " diag:", simplify(E['a']+E['e']+E['i']-rows[0]) == 0)
match = {}
for k1, val1 in E1.items():
    for k0, val0 in E0.items():
        r = simplify(val1 / val0)
        if r.is_number: match[k1] = (k0, r)
print("image entries as constant multiples of original entries:", match)
