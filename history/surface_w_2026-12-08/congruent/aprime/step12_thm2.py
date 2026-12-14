# Written with Claude (an AI model). Tier D. Theorem 2 (CP made uniform): the 16 Q(i)-points of
# C': y^2 = Z1 conj(Z2) Wt  (with x = i u:  y^2 = q(u) = (b u - a)(a u + b)(u^2 - 1)) are
#   u in {1, -1, a/b, -b/a} (y = 0);  u in {-r/s, s/r} (y in Q);  u in {(r+s)/(r-s), -(r-s)/(r+s)} (y in iQ);
#   x = +-1 (y = +-2 conj(tau)^2, +-2 tau^2).
# Symbolic check (sympy) that these are points, then the count of fibres of T' (r <= 300) with
# rank E_P = rank E_P^- = 0 (then E'(Q(i)) = Z/4 x Z/4 by Najman's list, so C'(Q(i)) = these 16 points).
import sys, json
import sympy as sp
r, s, u = sp.symbols('r s u')
s1, s2 = r**2 - s**2, 2*r*s; a, b = s1 + s2, s1 - s2
q = (b*u - a)*(a*u + b)*(u**2 - 1)
def is_sq(expr):
    e = sp.factor(sp.together(expr)); n, d = sp.fraction(e)
    return sp.factor(n), sp.factor(d)
for uu in [-r/s, s/r]:
    print('q(', uu, ') =', is_sq(q.subs(u, uu)))
for uu in [(r + s)/(r - s), -(r - s)/(r + s)]:
    print('-q(', uu, ') =', is_sq(-q.subs(u, uu)))
tau2 = s1 + sp.I*s2; t2b = s1 - sp.I*s2
for uu, yy in [(-sp.I, 2*t2b), (sp.I, 2*tau2)]:
    print('q(', uu, ') - y^2 =', sp.simplify(sp.expand(q.subs(u, uu) - yy**2)))
# x = 1 <-> u = -i: C' in x: y^2 = (ab Wt - 4 i s1 s2 t1 t2) Wt at (1,1): (2ab - 4 i s1 s2) * 2 = 4 conj(tau)^4
C = json.load(open('step5_certs_300.json'))
both0 = [k for k, v in C.items() if v['ranks']['E_P'][1] == 0 and v['ranks']['E_Pm'][1] == 0]
newly = [k for k in both0 if not C[k]['proved']]
print("T' r <= 300: rank E_P = rank E_P^- = 0 on", len(both0), both0, '; of these without another certificate:', newly)
