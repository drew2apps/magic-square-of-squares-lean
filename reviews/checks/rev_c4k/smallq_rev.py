# Written with Claude (an AI model), reviewer rev_c4k. Independent exhaustive check of step (3) of C4 at q = 3, 5, 7, 11, 13:
# for every non-residue kbar, every mbar != 0 and every point Rbar of z1^2 - k z3^2 + m z0^2 = 0 over F_q, some
# P in C_A(F_q) (x = z1^2, x - m = k z2^2, x + m = k z3^2) has H1(P) H2(P) != 0 (H1 = z2 - z3, H2 = m R0 + R1 z1 - k R3 z3).
for q in (3, 5, 7, 11, 13):
    sq = {(t*t) % q for t in range(q)}
    worst = None
    for k in range(1, q):
        if k in sq: continue
        for m in range(1, q):
            pts = [(z1, z2, z3) for z1 in range(q) for z2 in range(q) for z3 in range(q)
                   if (z1*z1 - m - k*z2*z2) % q == 0 and (z1*z1 + m - k*z3*z3) % q == 0]
            Rs = [(R0, R1, R3) for R0 in range(q) for R1 in range(q) for R3 in range(q) if (R0, R1, R3) != (0, 0, 0)
                  and (R1*R1 - k*R3*R3 + m*R0*R0) % q == 0]
            for (R0, R1, R3) in Rs:
                good = [P for P in pts if (P[1] - P[2]) % q and (m*R0 + R1*P[0] - k*R3*P[2]) % q]
                if worst is None or len(good) < worst[0]: worst = (len(good), k, m, (R0, R1, R3), len(pts))
    print('q', q, 'min #good points', worst[0], 'at k, m, R =', worst[1:4], '#C_A(F_q) there', worst[4])
