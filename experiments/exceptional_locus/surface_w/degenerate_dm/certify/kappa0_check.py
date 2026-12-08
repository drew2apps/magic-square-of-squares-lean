# Written with Claude (an AI model). Tier D. Exact symbolic check: (toS)^*(dX/(2Y+a1X+a3)) = -(1/2) du/V,
# generic in (s1, s2, e0, q) with q^2 = e0*ab (so it holds on every fibre, both signs of ab).
import cypari2
P = cypari2.Pari()
P('ap = -e0*s2^2; Bc = 4*ap; C = 6*ap; D = 4*ap; a1 = D/q; a2 = C - D^2/(4*q^2); a3 = 2*q*Bc')
P('f = ap*u^4 + 4*ap*u^3 + 6*ap*u^2 + 4*ap*u + q^2')
P('X = (2*q*(V + q) + D*u)/u^2; Y = (4*q^2*(V + q) + 2*q*(D*u + C*u^2) - D^2*u^2/(2*q))/u^3')
P('dX = deriv(X, u) + deriv(X, V)*deriv(f, u)/(2*V)')
P('expr = V*dX + (1/2)*(2*Y + a1*X + a3)')
num = P('numerator(expr)')
def reduce_var(pol, var, sq):
    # reduce polynomial pol in variable var modulo var^2 = sq
    if pol == 0: return P(0)
    d = int(P.poldegree(pol, var))
    out = P(0)
    for k in range(d + 1):
        c = P.polcoef(pol, k, var)
        out += c * sq**(k//2) * (P(var) if k % 2 else 1)
    return out
r1 = reduce_var(num, 'V', P('f'))
r2 = reduce_var(r1, 'q', P('e0*(s1^2 - s2^2)'))
print('numerator of V*dX/du + (1/2)(2Y + a1 X + a3), reduced mod V^2 = f(u), q^2 = e0 ab:', P.simplify(r2))
print('denominator nonzero generically:', P('denominator(expr)') != 0)
