# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# S2 for M4a, stage 3: Nagell-Lutz argument. x(P + P^conj) = num+/(4 (r-s)^2 (r+s)^2 N^4) on M4a^{ab};
# x of the image of P - P^conj on M4a^{-ab} = num-/(16 r^2 s^2 N^4). If Res(num+-, N) has no prime >= 5, then every
# prime p | N (p = 1 mod 4, p >= 5; N >= 5 is odd and prime to 3) gives v_p(x) < 0: not integral, so not torsion.
# Also checks Im x1 != 0 for r > s > 0 (validity of the chord formula). Written with Claude (an AI model). Tier D.
import sympy as sp, pickle
r, s = sp.symbols('r s'); I_ = sp.I
st2 = pickle.load(open('s2_m4a_stage2.pkl', 'rb')); st3 = pickle.load(open('s2_m4a_stage3.pkl', 'rb'))
x1 = sp.expand(st2['x1'])
im = sp.expand((x1 - x1.subs(I_, -I_))/(2*I_)); re = sp.expand((x1 + x1.subs(I_, -I_))/2)
print('Im x1 =', sp.factor(im))
N = r*r + s*s
def hres(f, g):
    F1 = sp.Poly(sp.expand(f.subs(s, 1)), r); G1 = sp.Poly(sp.expand(g.subs(s, 1)), r)
    return sp.resultant(F1.as_expr(), G1.as_expr(), r), F1.degree(), sp.Poly(f, r, s).total_degree()
for nm in ('plus', 'minus'):
    n, dn = st3[nm]
    n = sp.expand(n); cont = sp.Poly(n, r, s).content() if hasattr(sp.Poly(n, r, s), 'content') else None
    R, d1, d0 = hres(n, N)
    print(nm, 'denominator', sp.factor(dn), '| numerator content', sp.Poly(n, r, s).content(), '| deg', d0, '(dehomog deg', d1, ')')
    print('  Res(num, N) primes:', sp.factorint(abs(int(R))) if R != 0 else 'ZERO')
    for g, gn in ((r - s, 'r-s'), (r + s, 'r+s')):
        R2, _, _ = hres(n, g); print('  Res(num,', gn, ') primes:', sp.factorint(abs(int(R2))) if R2 != 0 else 'ZERO')
    print('  num at r=0:', sp.factor(n.subs(r, 0)), ' at s=0:', sp.factor(n.subs(s, 0)))
# real roots of Im x1 / s in r/s
fac = sp.factor_list(im)
print('Im x1 factors:', fac)
