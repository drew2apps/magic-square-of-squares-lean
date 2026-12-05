# Written by an AI model (ms), not read by a person.
# Split elliptic factors (t -> -t quotients of the sigma-invariant pieces) at the five open square-type rows:
# PARI ellrank with effort 4 ([r, R, s] : r <= rank <= R), rational 2-torsion, torsion order.
import sys, cypari2
pari = cypari2.Pari(); pari.allocatemem(1500*10**6)
def forms(m, n):
    t = pari('t')
    return {'0': m*m + n*n*t*t, '8': n*n + m*m*t*t, 'L': (m+n)**2*(t-1)**2 + (m-n)**2*(t+1)**2,
            'U': (m-n)**2*(t-1)**2 + (m+n)**2*(t+1)**2, '4': 2*(m*m+n*n)*(t*t+1)}
PIECES = ['084', 'LU0', 'LU8', 'LU4', '08LU', 'LU04']
for arg in sys.argv[2:]:
    m, n = map(int, arg.split(',')); F = forms(m, n); res = {}
    for T in PIECES:
        f = 1
        for j in T: f *= F[j]
        g = pari.substpol(f, 't^2', 'x')
        for name, h in (('E1', g), ('E2', pari('x') * g)):
            if int(pari.poldegree(h, 'x')) not in (3, 4): continue
            E = pari.ellinit(pari.ellminimalmodel(pari.ellinit(pari.ellfromeqn(pari('y')**2 - h))))
            r = pari.ellrank(E, int(sys.argv[1]))
            tor = pari.elltors(E)
            res[T + name] = (int(r[0]), int(r[1]), int(r[2]), int(tor[0]))
    print((m, n), res, flush=True)
