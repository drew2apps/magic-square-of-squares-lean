# Written by an AI model (ms), not read by a person.
# Elliptic factors of the sigma-invariant pieces (f(t) = g(t^2)): E1: y^2 = g(x), E2: y^2 = x g(x); ranks by PARI ellrank.
import sys, cypari2
pari = cypari2.Pari(); pari.allocatemem(800*10**6)
def forms(m, n):
    t = pari('t')
    return {'0': m*m + n*n*t*t, '8': n*n + m*m*t*t, 'L': (m+n)**2*(t-1)**2 + (m-n)**2*(t+1)**2,
            'U': (m-n)**2*(t-1)**2 + (m+n)**2*(t+1)**2, '4': 2*(m*m+n*n)*(t*t+1)}
for arg in sys.argv[1:]:
    m, n = map(int, arg.split(',')); F = forms(m, n); res = {}
    for T in ['084', 'LU0', 'LU8', 'LU4', '08LU', '084LU', '0LU4'.replace('0LU4','LU04')]:
        f = 1
        for j in T: f *= F[j]
        # substitute t^2 = x: f is even in t
        g = pari.substpol(f, 't^2', 'x')
        for name, h in (('E1', g), ('E2', pari('x') * g)):
            deg = int(pari.poldegree(h, 'x'))
            if deg not in (3, 4): res[T + name] = 'genus>1'; continue
            try:
                E = pari.ellinit(pari.ellfromeqn(pari('y')**2 - h))
                r = pari.ellrank(E); res[T + name] = (int(r[0]), int(r[1]))
            except Exception as e: res[T + name] = 'nopt'
    print((m, n), res, flush=True)
