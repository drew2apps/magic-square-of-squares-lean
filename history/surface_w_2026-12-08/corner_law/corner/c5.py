# Written with Claude (an AI model). The genus-5 curve C5 inside V (a = b in the Lucas form):
#   1+x  1-2x  1+x
#   1    1     1          (e = 1; all nine entries squares iff 1+-x, 1+-2x are squares)
#   1-x  1+2x  1-x
# On C5: z4 = z6 = 1 (t_b = 4 = 1), z3 = z1, z7 = z9 (t_e = t_d). Classes t_a = 2+z2+z8, t_d = 2+z9+z1.
# (1) For every prime l = +-1 (mod 8), 7 <= l <= LMAX: search x in F_l with 1+-x, 1+-2x nonzero squares and
#     chi(t_a) = -1, chi(t_d) = +1 (t_a, t_d nonzero mod l). Such an F_l-point lifts by Hensel (all roots simple units)
#     to an l-adic point of V with class tuple (e, 1, 1, 1).
# (2) Character statistics of t_a, t_d, t_a t_d on C5(F_l) for a few l (both values occur -> not constant * square).
import sys
from sympy import primerange
LMAX = int(sys.argv[1])
def sqrt_mod(a, l):
    a %= l
    if a == 0: return 0
    if pow(a, (l-1)//2, l) != 1: return None
    if l % 4 == 3: return pow(a, (l+1)//4, l)
    # Tonelli-Shanks
    q, s = l-1, 0
    while q % 2 == 0: q //= 2; s += 1
    z = 2
    while pow(z, (l-1)//2, l) != l-1: z += 1
    m, c, t, r = s, pow(z, q, l), pow(a, q, l), pow(a, (q+1)//2, l)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1: t2 = t2*t2 % l; i += 1
        b = pow(c, 1 << (m-i-1), l); m, c, t, r = i, b*b % l, t*b*b % l, r*b % l
    return r
def chi(a, l):
    a %= l
    return 0 if a == 0 else (1 if pow(a, (l-1)//2, l) == 1 else -1)
missing = []; count = 0
for l in primerange(7, LMAX+1):
    if l % 8 not in (1, 7): continue
    count += 1; ok = False
    for x in range(2, l-1):
        v = [(1+x) % l, (1-x) % l, (1-2*x) % l, (1+2*x) % l]
        if any(w == 0 or chi(w, l) != 1 for w in v): continue
        z1, z9, z2, z8 = [sqrt_mod(w, l) for w in v]
        ta, td = (2+z2+z8) % l, (2+z9+z1) % l
        if ta and td and chi(ta, l) == -1 and chi(td, l) == 1: ok = True; break
    if not ok: missing.append(l)
print('primes l = +-1 mod 8 in [7,', LMAX, ']:', count, '; no C5 point with tuple (e,1,1,1):', missing)
for l in [71, 1009, 10007 if 10007 % 8 in (1,7) else 10009, 100007 if False else 99991]:
    if l % 8 not in (1, 7): continue
    st = {}
    for x in range(l):
        v = [(1+x) % l, (1-x) % l, (1-2*x) % l, (1+2*x) % l]
        if any(w == 0 or chi(w, l) != 1 for w in v): continue
        z1, z9, z2, z8 = [sqrt_mod(w, l) for w in v]
        k = (chi(2+z2+z8, l), chi(2+z9+z1, l)); st[k] = st.get(k, 0) + 1
    print('l =', l, 'x-values on C5 by (chi(t_a), chi(t_d)):', dict(sorted(st.items())))
