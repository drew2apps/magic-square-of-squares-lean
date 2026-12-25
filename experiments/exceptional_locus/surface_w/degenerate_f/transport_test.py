# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# Numerical test of the transport claim: f-side functions = E_n-side functions at rho' = a/|b| (c <-> i swapped),
# via the global identity at the f-degenerate points: 8 Psi^f_1 = +-4 h(G_f) (x = +-1 vs x = +-i), Psi^f_i = 0.
# Archimedean part by c0sym's evaluator (read-only import); remainder identified by lindep in log p.
# Written with Claude (an AI model), agent B1, 23 Dec 2026. Tier D.
import sys, cmath, math
sys.path.insert(0, '../degenerate_sym')
import geval
from geval import Rho, pari as gp
import cypari2
def run(r, s):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s
    rho = a/abs(b)
    R = Rho(rho)
    z8 = cmath.exp(1j*math.pi/4)
    vals = {}
    for k in range(4):
        x = 1j**k
        for sg in (1, -1):
            t = x/z8
            # second factor: t2' = i * conj(x)/z8 = 1/t
            assert abs(t*(1j*x.conjugate()/z8) - 1) < 1e-12
            vals[(k, sg)] = (R.g(t, 1, sg, sg), R.g(t, 1j, sg, sg))
    # PARI h(G_Q), G_Q = (c_h, 2 N s1 s2) on y^2 = x^3 - (ab)^2 x ; h(G_f) = h(G_Q)/2
    E = gp.ellinit([0, 0, 0, -(a*b)**2, 0])
    hQ = float(gp.ellheight(E, [N*N, 2*N*s1*s2])); hf = hQ/2
    return dict(a=a, b=b, N=N, s1=s1, s2=s2, rho=rho, hf=hf, vals=vals)
if __name__ == '__main__':
    for arg in sys.argv[1:]:
        r, s = map(int, arg.split('+'))
        o = run(r, s)
        v = o['vals']
        print(arg, 'a, b =', o['a'], o['b'], 'rho_f = %.5f' % (1/o['rho']), 'h(G_f) = %.6f' % o['hf'], '8h = %.6f' % (8*o['hf']))
        for key in sorted(v):
            print('   x = i^%d, sign %+d : g_oo(c=1) = %+.6f  g_oo(c=i) = %+.6f' % (key[0], key[1], v[key][0], v[key][1]))
