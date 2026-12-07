# Written with Claude (an AI model): a program of the separate AI review REV-L, 6 December 2026 (UTC), of the forced-class
# research rounds r30-r33; copied by INT31 (release 0.9.1), unchanged below these two lines. Not checked by a person.
# REV-L (own code): exact identities of the partner swap, from the repository's definitions (G1Full.lean):
# F0 = m^2 + n^2 t^2, F8 = n^2 + m^2 t^2, F4 = (m^2+n^2)(t^2+1)/2, L = F4 - 2mnt, U = F4 + 2mnt.
# r30 uses ff0 = F0, ff8 = F8, ff4 = 4 F4, ffL = 4 L, ffU = 4 U (checked here too).
# Also: the automorphism group of C: y^2 = L U F4 (in tau) contains D4 (non-commuting lifts).
from sympy import symbols, simplify, expand, factor, Rational, cancel
m, n, t, tau, y = symbols('m n t tau y')
def F(mm, nn, tt):
    F4 = (mm**2 + nn**2)*(tt**2 + 1)/2
    return {'F0': mm**2 + nn**2*tt**2, 'F8': nn**2 + mm**2*tt**2, 'F4': F4,
            'L': F4 - 2*mm*nn*tt, 'U': F4 + 2*mm*nn*tt}
ff = {'ff0': lambda a, b, x: a**2 + b**2*x**2, 'ff8': lambda a, b, x: b**2 + a**2*x**2,
      'ff4': lambda a, b, x: 2*(a**2 + b**2)*(x**2 + 1),
      'ffL': lambda a, b, x: (a+b)**2*(x-1)**2 + (a-b)**2*(x+1)**2,
      'ffU': lambda a, b, x: (a-b)**2*(x-1)**2 + (a+b)**2*(x+1)**2}
G = F(m, n, t)
print('ff4 == 4 F4:', expand(ff['ff4'](m, n, t) - 4*G['F4']) == 0)
print('ffL == 4 L :', expand(ff['ffL'](m, n, t) - 4*G['L']) == 0)
print('ffU == 4 U :', expand(ff['ffU'](m, n, t) - 4*G['U']) == 0)
R, S = (m + n)/2, (m - n)/2
tt = (tau + 1)/(tau - 1)
claims = [('ff0', 'ffL', Rational(1, 4)), ('ff8', 'ffU', Rational(1, 4)), ('ff4', 'ff4', 1)]
for a, b, k in claims:
    lhs = ff[a](R, S, tt); rhs = k*ff[b](m, n, tau)/(tau - 1)**2
    print(f'{a}(R,S,t) == {k}*{b}(m,n,tau)/(tau-1)^2 :', simplify(lhs - rhs) == 0)
# non-halved direction: (m, n) = (R+S, R-S) from (R, S): F0(m,n,t') with t' = (tau+1)/(tau-1) vs cells of (R,S) at tau
Rs, Ss = symbols('R S')
H = F(Rs + Ss, Rs - Ss, tt); K = F(Rs, Ss, tau)
for a, b in [('F0', 'L'), ('F8', 'U'), ('F4', 'F4'), ('L', 'F0'), ('U', 'F8')]:
    print(f'{a}(R+S,R-S,t\') * (tau-1)^2 / 4 == {b}(R,S,tau):', simplify(H[a]*(tau-1)**2/4 - K[b]) == 0)
# the involution t -> -t corresponds to tau -> 1/tau under t = (tau+1)/(tau-1)
print('t(1/tau) == -t(tau):', simplify(tt.subs(tau, 1/tau) + tt) == 0)
print('1/t(tau) == t(-tau):', simplify(1/tt - tt.subs(tau, -tau)) == 0)
# D4: f(tau) = L U F4 (m, n, tau) is even and palindromic (degree 6)
f = expand(G['L']*G['U']*G['F4']).subs(t, tau)
print('f even:', expand(f - f.subs(tau, -tau)) == 0)
print('f palindromic (f(1/tau) tau^6 == f):', simplify(f.subs(tau, 1/tau)*tau**6 - f) == 0)
g = expand(G['F0']*G['F8']*G['F4']).subs(t, tau)
print('F0F8F4 even:', expand(g - g.subs(tau, -tau)) == 0, ' palindromic:', simplify(g.subs(tau, 1/tau)*tau**6 - g) == 0)
# lifts alpha(tau,y) = (-tau, y), beta(tau,y) = (1/tau, y/tau^3): alpha.beta = iota.beta.alpha (iota: y -> -y)
al = lambda P: (-P[0], P[1]); be = lambda P: (1/P[0], P[1]/P[0]**3)
ab = al(be((tau, y))); ba = be(al((tau, y)))
print('alpha.beta(tau,y) =', ab, ' beta.alpha(tau,y) =', ba,
      ' => alpha.beta = iota.beta.alpha:', simplify(ab[0] - ba[0]) == 0 and simplify(ab[1] + ba[1]) == 0)
