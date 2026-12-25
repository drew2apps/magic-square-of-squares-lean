# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_b3box. INT094 added this line and made the machine paths relative; nothing else changed.
# ecurve2: the E-curves CO(t, th) = 0 (T = O) and CT(t, th) = 0 (T = T0) over Q, uniformly in tau, by univariate
# polynomial arithmetic in th (highest priority) over Q(i)(t). Then factor over Q[t, th].
import sys, time; sys.path.insert(0, '.')
from rb import *
t0 = time.time()
setup(); maps()
gp('th = varhigher("th")')
gp('Nx = 1 + ii*th; Dx = 1 - ii*th; U = cc*Dx; V = Nx - X0*Dx; b2 = 4*A2; b4 = 2*A4; b6 = 4*A6; b8 = 4*A2*A6 - A4^2')
gp('N4 = U^4 - b4*U^2*V^2 - 2*b6*U*V^3 - b8*V^4; D4 = V*(4*U^3 + b2*U^2*V + 2*b4*U*V^2 + b6*V^3)')
gp('Fn = mu^2*(3*N4 + A2*D4); Fd = 3*D4')
gp('cjp(P) = Pol(apply(c -> subst(lift(c), w, -w)*Mod(1, w^2+1), Vec(P)), th)')
gp('cFn = cjp(Fn); cFd = cjp(Fd)')
k0 = [k for k in (2, 3, 4) if gp(f'polcoef(lift(TT[{k}][1]), 1, w) == 0')][0]
gp(f'e0 = polcoef(lift(TT[{k0}][1]), 0, w); fp = 3*e0^2 + MA')
gp('PO = Fn*cFd - cFn*Fd; PT = (Fn - e0*Fd)*(cFn - e0*cFd) - fp*Fd*cFd')
print('built', round(time.time()-t0, 1), flush=True)
# PO is purely imaginary, PT real: take the w-coefficient / constant part, coefficientwise
gp('re(P, j) = Pol(apply(c -> polcoef(lift(c), j, w), Vec(P)), th)')
gp('PO1 = re(PO, 1); PO0 = re(PO, 0); PT0 = re(PT, 0); PT1 = re(PT, 1)')
print('checks: Re PO == 0:', gp('PO0 == 0'), ' Im PT == 0:', gp('PT1 == 0'), flush=True)
for nm in ('PO1', 'PT0'):
    gp(f'{nm} = {nm}*denominator(content({nm})); {nm} = {nm}/content({nm})')
    print(nm, 'deg th', gp(f'poldegree({nm}, th)'), 'deg t', gp(f'poldegree({nm}, t)'), flush=True)
    gp(f'fa_{nm} = factor({nm})')
    f = gp(f'fa_{nm}')
    for j in range(len(f[0])):
        p = f[0][j]
        print('   factor: mult', f[1][j], 'deg_th', gp(f'poldegree({p}, th)'), 'deg_t', gp(f'poldegree({p}, t)'), ':', str(p)[:160], flush=True)

gp('R4 = fa_PO1[5,1]; P8 = fa_PT0[1,1]')
print('R4 =', gp('R4'))
import itertools
ths = ['th', '-th', '1/th', '-1/th']; ts = ['t', '-t', '1/t', '-1/t']
for nm in ('R4', 'P8'):
    inv = []
    h = gp(f'{nm}/content({nm})')
    for a, b in itertools.product(ths, ts):
        if a == 'th' and b == 't': continue
        g = gp(f'my(g = numerator(subst(subst({nm}, th, {a}), t, {b}))); g/content(g)')
        if gp(f'{g} == {h}') or gp(f'{g} == -{h}'): inv.append((a, b))
    print(nm, 'invariant under:', inv)
