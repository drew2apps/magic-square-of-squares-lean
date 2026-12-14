# Written with Claude (an AI model). Reviewer's own symbolic check (sympy, independent of the authors' PARI code):
# for alpha in a small box and T in E[2], is alpha G + T real (|x_D| = 1) for some rational t = r/s > 1?
# Model ab*y^2 = s1^2 - s2^2 x^4 with r = t, s = 1; G = image of (x, y) = (i, +1); inverse map of Washington.
import sympy as sp, sys, json, time
t = sp.symbols('t', positive=True)
I = sp.I
s1 = t**2 - 1; s2 = 2*t; ab = sp.expand(s1**2 - s2**2); M = s1*s2; n = sp.expand(ab*M)
A = -ab*s2**2; q = ab; d = 4*A; c = 6*A; b = 4*A
a1 = sp.cancel(d/q); a2 = sp.cancel(c - d**2/(4*q**2)); a3 = sp.expand(2*q*b)
AS = sp.expand(4*n**2)
def simp(e): return sp.cancel(sp.together(e))
def fwd(x, Y1):
    u = x - 1; v = ab*Y1
    X = (2*q*(v+q) + d*u)/u**2
    Yw = (4*q**2*(v+q) + 2*q*(d*u + c*u**2) - d**2*u**2/(2*q))/u**3
    return [simp(X - 2*ab*s2**2), simp(Yw + (a1*X + a3)/2)]
def add(P, Q):
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P; x2, y2 = Q
    if simp(x1 - x2) == 0:
        if simp(y1 + y2) == 0: return None
        lam = (3*x1**2 + AS)/(2*y1)
    else: lam = (y2 - y1)/(x2 - x1)
    lam = simp(lam); x3 = simp(lam**2 - x1 - x2); return [x3, simp(lam*(x1 - x3) - y1)]
def neg(P): return None if P is None else [P[0], simp(-P[1])]
def mul(P, k):
    if k < 0: return mul(neg(P), -k)
    R = None; B = P
    while k:
        if k & 1: R = add(R, B)
        B = add(B, B); k >>= 1
    return R
def mI(P): return None if P is None else [simp(-P[0]), simp(I*P[1])]
def xD(P):
    if P is None: return sp.Integer(1)
    X = P[0] + 2*ab*s2**2; Yw = P[1] - (a1*X + a3)/2
    X = simp(X); Yw = simp(Yw)
    Nu = simp(2*q*(X + c) - d**2/(2*q))
    if Yw == 0 and Nu == 0:
        return simp(1 + (X*d/(2*q**2) + b)/(X**2/(4*q**2) - A))   # Washington's 0/0 branch
    return simp(1 + Nu/Yw)
def check(K):
    G = fwd(I, 1); iG = mI(G)
    T = [None, [sp.Integer(0), sp.Integer(0)], [simp(2*I*n), sp.Integer(0)], [simp(-2*I*n), sp.Integer(0)]]
    out = []
    for aa in range(-K, K+1):
        for bb in range(-K, K+1):
            base = add(mul(G, aa), mul(iG, bb))
            for j, Tj in enumerate(T):
                P = add(base, Tj)
                x = xD(P)
                xc = x.subs(I, -I) if x.has(I) else x       # conj of coefficients (t real)
                Nm1 = sp.factor(simp(sp.expand(x*sp.conjugate(x).subs(sp.conjugate(t), t) - 1)))
                num = sp.numer(sp.together(Nm1))
                if sp.simplify(num) == 0:
                    out.append(dict(a=aa, b=bb, T=j, identically_real=True)); continue
                pnum = sp.Poly(sp.expand(num), t)
                rr = [rt for rt in sp.Poly(pnum, t).ground_roots() ] if False else None
                rats = [z for z in sp.roots(pnum, filter='Q', multiple=False).keys()] if pnum.degree() <= 6 else None
                # rational roots via factor_list over QQ: linear factors
                fl = sp.factor_list(pnum.as_expr(), t)[1]
                lin = [sp.solve(f, t)[0] for f, m in fl if sp.Poly(f, t).degree() == 1]
                lin_gt1 = [z for z in lin if z.is_rational and z > 1]
                out.append(dict(a=aa, b=bb, T=j, identically_real=False, deg=pnum.degree(), rational_roots=[str(z) for z in lin],
                                rational_roots_gt1=[str(z) for z in lin_gt1]))
    return out
if __name__ == '__main__':
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    t0 = time.time(); res = check(K)
    for r_ in res:
        if r_['identically_real'] or r_.get('rational_roots_gt1') or (abs(r_['a']) <= 1 and abs(r_['b']) <= 1):
            print(r_)
    print('identically real:', [(r_['a'], r_['b'], r_['T']) for r_ in res if r_['identically_real']])
    print('with a rational root t > 1:', [(r_['a'], r_['b'], r_['T']) for r_ in res if r_.get('rational_roots_gt1')])
    print('cases', len(res), 'time', round(time.time()-t0,1))
    json.dump(res, open(f'box16_K{K}.json','w'), indent=1)
