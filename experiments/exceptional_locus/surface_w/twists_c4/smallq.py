# Written with Claude (an AI model), agent C4K. Finite check for the local terms at q in {3,5,7}, q not dividing 2km, (k/q) = -1:
# for every nonresidue k, every m != 0 mod q, H1 = z2 - z3 (tangent at (0:1:1) of Q1) and every tangent H2 of the conic
# Q2: z1^2 - k z3^2 + m z0^2 = 0 at an F_q-point R2, is there an F_q-point of C_A (z1^2 - k z2^2 = m z0^2,
# z1^2 - k z3^2 = -m z0^2) with H1*H2 != 0?  If yes the point lifts (C_A smooth mod q) and the term (H1 H2, k)_q is 1.
import itertools
for q in [3, 5, 7]:
    nonres = [x for x in range(1, q) if pow(x, (q-1)//2, q) == q-1]
    worst = None; bad = []
    for k in nonres:
        for m in range(1, q):
            pts = []
            for z in itertools.product(range(q), repeat=4):
                if z == (0, 0, 0, 0): continue
                # projective normalisation: first nonzero coordinate = 1
                fn = next(t for t in z if t);
                if fn != 1: continue
                z0, z1, z2, z3 = z
                if (z1*z1 - k*z2*z2 - m*z0*z0) % q == 0 and (z1*z1 - k*z3*z3 + m*z0*z0) % q == 0: pts.append(z)
            R2s = [r for r in itertools.product(range(q), repeat=3) if r != (0,0,0) and next(t for t in r if t) == 1
                   and (r[1]**2 - k*r[2]**2 + m*r[0]**2) % q == 0]
            for R in R2s:
                # tangent of z1^2 - k z3^2 + m z0^2 at R: m R0 z0 + R1 z1 - k R3 z3
                good = [P for P in pts if (P[2]-P[3]) % q and (m*R[0]*P[0] + R[1]*P[1] - k*R[2]*P[3]) % q]
                if not good: bad.append((k, m, R))
            if worst is None or len(pts) < worst: worst = len(pts)
    print('q', q, 'min #C_A(F_q)', worst, 'configs with no good point:', bad)
