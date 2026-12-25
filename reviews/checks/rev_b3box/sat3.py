# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_b3box. INT094 added this line and made the machine paths relative; nothing else changed.
import cypari2; gp = cypari2.Pari()
def locsol(coeffs, p, k):
    """Is y^2 = F(t, s) (F homogeneous quartic, coefficients high->low) solvable mod p^k with (t, s) primitive, y any?
       False proves no Q_p-point (hence no Q-point)."""
    m = p**k; sq = set((y*y) % m for y in range(m))
    for t in range(m):
        for s in range(m):
            if t % p == 0 and s % p == 0: continue
            F = sum(c * t**(4-j) * s**j for j, c in enumerate(coeffs)) % m
            if F in sq: return True
    return False
cases = {'2(t^4-6t^2+1)': [2, 0, -12, 0, 2], '-2(t^4-6t^2+1)': [-2, 0, 12, 0, -2], '-S4(v)': [-1, 8, -248, 928, -1168]}
for nm, c in cases.items():
    f = '+'.join(f'({a})*x^{4-j}' for j, a in enumerate(c))
    pts = gp(f'hyperellratpoints({f}, 3000)')
    bad = [(p, k) for p, k in ((2, 5), (3, 3), (5, 2), (7, 2), (11, 1), (13, 1)) if not locsol(c, p, k)]
    W = gp(f'ellfromeqn(y^2 - ({f}))'); E = gp.ellinit(W)
    print(nm, '| rational points, height <= 3000:', pts, '| no solutions mod p^k for:', bad, '| real roots:', gp(f'#polrootsreal({f})'), '| Jacobian rank bounds:', gp.ellrank(E)[:2])
print('Q16 real roots:', gp('#polrootsreal((x^8 - 4*x^7 + 4*x^6 + 28*x^5 + 6*x^4 - 28*x^3 + 4*x^2 + 4*x + 1)*(x^8 + 4*x^7 + 4*x^6 - 28*x^5 + 6*x^4 + 28*x^3 + 4*x^2 - 4*x + 1))'), '(so Q16 > 0 on R and -Q16 is never a square)')
