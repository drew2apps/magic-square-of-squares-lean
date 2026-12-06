# Written by an AI model (ms), not read by a person.
# All genus-1 'slots' of J(C): the ten E_ij and the t -> -t quotients of the sigma-invariant pieces (y^2 = g(x),
# y^2 = x g(x) with f(t) = g(t^2), when of genus 1); slots are distinct isotypic pieces for <deck group, sigma>, so maps
# through distinct slots are independent. Group the slots into Q-isogeny classes (ellisomat, minimal models):
# mu(class) >= number of slots in it. Ranks: ellrank effort 4 over all members (max lower, min upper).
import sys, cypari2
pari = cypari2.Pari(); pari.allocatemem(1500*10**6)
def forms(m, n):
    t = pari('t')
    return {'0': m*m + n*n*t*t, '8': n*n + m*m*t*t, 'L': (m+n)**2*(t-1)**2 + (m-n)**2*(t+1)**2,
            'U': (m-n)**2*(t-1)**2 + (m+n)**2*(t+1)**2, '4': 2*(m*m+n*n)*(t*t+1)}
def mm(E): M = pari.ellminimalmodel(E); return tuple(int(M[k]) for k in range(5))
for arg in sys.argv[1:]:
    m, n = map(int, arg.split(',')); F = forms(m, n); slots = {}
    for T in ['08', 'LU', '04', '84', 'L4', 'U4', '0L', '0U', '8L', '8U']:
        slots[T] = pari.ellinit(pari.ellfromeqn(pari('y')**2 - F[T[0]]*F[T[1]]))
    for T in ['084', 'LU0', 'LU8', 'LU4', '08LU', 'LU04', 'LU84']:
        f = 1
        for j in T: f *= F[j]
        g = pari.substpol(f, 't^2', 'x')
        for nm, h in (('E1', g), ('E2', pari('x')*g)):
            if int(pari.poldegree(h, 'x')) in (3, 4):
                slots[T+nm] = pari.ellinit(pari.ellfromeqn(pari('y')**2 - h))
    cls = []   # list of (set of minimal models, [slot names])
    for nm, E in slots.items():
        k = mm(E)
        for c in cls:
            if k in c[0]: c[1].append(nm); break
        else:
            iso = {mm(pari.ellinit(c[0])) for c in pari.ellisomat(E)[0]}
            cls.append((iso, [nm]))
    out = []
    for iso, names in cls:
        E = slots[names[0]]
        lo, up = -1, 99
        for nm in names:
            r = pari.ellrank(pari.ellinit(pari.ellminimalmodel(slots[nm])), 4); lo = max(lo, int(r[0])); up = min(up, int(r[1]))
        out.append((names, len(names), (lo, up), 'DM' if up < len(names) else ('?' if lo < len(names) else '-')))
    print((m, n), [o for o in out if o[3] != '-'] or 'no class with rank < slots', flush=True)
    print('   all classes:', [(o[0], o[2]) for o in out], flush=True)
