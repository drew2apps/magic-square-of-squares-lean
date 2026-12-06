"""z42: the symmetry identities of LL-S and of LL-5 D3, and two identities of the D2 completion, by sympy expansion.
Written by an AI model (z42), not read by a person."""
from sympy import symbols, I, expand, conjugate, simplify, sqrt
m, n, u, v = symbols('m n u v', real=True)
g = lambda m, n, u, v: (m*v + I*n*u, n*v - I*m*u, (m+n)*(u-v) + I*(m-n)*(u+v), (m-n)*(u-v) + I*(m+n)*(u+v))
c = lambda z: expand(conjugate(z))
G = g(m, n, u, v); Gm = g(m, n, -u, v); Gs = g(n, m, u, v); Gw = g(m, n, v, u)
checks = {
 'LL-S g0(-u,v) = conj g0': expand(Gm[0] - c(G[0])), 'LL-S g8(-u,v) = conj g8': expand(Gm[1] - c(G[1])),
 'LL-S gL(-u,v) = -i conj gU': expand(Gm[2] + I*c(G[3])), 'LL-S gU(-u,v) = -i conj gL': expand(Gm[3] + I*c(G[2])),
 'swap g0(n,m) = conj g8(m,n)': expand(Gs[0] - c(G[1])), 'swap g8(n,m) = conj g0(m,n)': expand(Gs[1] - c(G[0])),
 'swap gL(n,m) = conj gL': expand(Gs[2] - c(G[2])), 'swap gU(n,m) = -conj gU': expand(Gs[3] + c(G[3])),
 'D3 g0(v,u) = i g8': expand(Gw[0] - I*G[1]), 'D3 g8(v,u) = -i g0': expand(Gw[1] + I*G[0]),
 'D3 gL(v,u) = -conj gL': expand(Gw[2] + c(G[2])), 'D3 gU(v,u) = -conj gU': expand(Gw[3] + c(G[3])),
 '-i = (1-i)^2 / 2': expand(-I - (1-I)**2/2),
}
for k, val in checks.items(): print('%-34s %s' % (k, 'holds' if val == 0 else 'FAILS: %s' % val))
# D2: with iota^2 = -1, (1 - iota)/(1 + iota) = -iota and gL^+ = (1+iota) P, gU^- = (1-iota) Q exactly
io, w, c_ = symbols('iota w c')
mm = io*n + w                       # m = iota n + 5^c w, with 5^c w written as w
gLp = (mm+n)*(u-v) + io*(mm-n)*(u+v); gUm = (mm-n)*(u-v) - io*(mm+n)*(u+v)
P = -2*n*v + w*u - w*v*(-io); Q = 2*n*v + w*u - w*v*io
red = lambda e: expand(e).subs(io**3, -io).subs(io**2, -1)
print('%-34s %s' % ('D2 gL+ = (1+iota) P', 'holds' if red(gLp - (1+io)*P) == 0 else red(gLp - (1+io)*P)))
print('%-34s %s' % ('D2 gU- = (1-iota) Q', 'holds' if red(gUm - (1-io)*Q) == 0 else red(gUm - (1-io)*Q)))
print('%-34s %s' % ('(1-iota) = -iota (1+iota)', 'holds' if red((1-io) + io*(1+io)) == 0 else 'FAILS'))
import sys
good = all(v == 0 for v in checks.values()) and red(gLp - (1+io)*P) == 0 and red(gUm - (1-io)*Q) == 0 and red((1-io) + io*(1+io)) == 0
print('# matches' if good else '# DIFFERS'); sys.exit(0 if good else 1)
