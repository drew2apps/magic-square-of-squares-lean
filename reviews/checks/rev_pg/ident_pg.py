Written with Claude (an AI model)
# REV_PG: own exact checks of proof_g identities I1-I7 and of the corner residue, over finite fields.
# Part 1: P = 2^127 - 1 (P = 3 mod 4, so F_P[i] is a field and "eta is real" is a real test), random points of X^(d).
# Part 2: P = 1 mod 8 small primes, points of D3+ = {Z3_+ = 0} obtained by solving for sigma (author solved for tau),
#         residue 2 k d s1 s2 square?  plus control.  python3 -I -c "$(tail -n +2 ident_pg.py)"
import random
random.seed(20261224)
P = 2 ** 127 - 1
def inv(a): return pow(a % P, P - 2, P)
def sq(a):
    a %= P
    r = pow(a, (P + 1) // 4, P)
    return r if r * r % P == a else None
def m(a, b): return ((a[0] * b[0] - a[1] * b[1]) % P, (a[0] * b[1] + a[1] * b[0]) % P)
def ad(a, b): return ((a[0] + b[0]) % P, (a[1] + b[1]) % P)
def cj(a): return (a[0], -a[1] % P)
def N(a): return (a[0] * a[0] + a[1] * a[1]) % P
def sc(c, a): return (c * a[0] % P, c * a[1] % P)
def ginv(a): n = inv(N(a)); return (a[0] * n % P, -a[1] * n % P)
def gp(p):
    x = 1
    while True:
        y2 = p - x * x; y = int(round(y2 ** 0.5))
        if y * y == y2 and y % 2 == 0: return (x, y)
        x += 2
def fac(n):
    f = []; q = 2
    while q * q <= n:
        while n % q == 0: f.append(q); n //= q
        q += 1
    if n > 1: f.append(n)
    return f
def piof(k):
    pi = (1, 0)
    for q in fac(k): pi = m(pi, gp(q))
    return pi
fails = {}
def chk(nm, ok):
    fails.setdefault(nm, [0, 0]); fails[nm][0] += 1; fails[nm][1] += (not ok)
signs = {}
for (k, d) in ((977, 7), (977, 31), (1513, 47), (1241, 119), (617, 23), (2713, 799), (4561, 41), (977, 1)):
    pi = piof(k); npts = 0
    while npts < 1500:
        r, s, u, v = [random.randrange(P) for _ in range(4)]
        T = m(pi, m((r, s), (r, s))); S = m(pi, m((u, v), (u, v)))
        s1, s2 = T; t1, t2 = S
        A, B = (t1 + t2) % P, (t1 - t2) % P
        X3, Y3, X4, Y4 = A * s1 % P, B * s2 % P, B * s1 % P, A * s2 % P
        Z3, Z4 = (X3, Y3), (X4, Y4)
        F3, F4 = N(Z3), N(Z4)
        y3, y4 = sq(F3), sq(F4)
        if not y3 or not y4: continue
        y3 = y3 * random.choice((1, -1)) % P; y4 = y4 * random.choice((1, -1)) % P
        Z34 = m(Z3, Z4); X34, Y34 = Z34; y34 = y3 * y4 % P
        w = sq(2 * d * (y34 + X34))
        if not w: continue
        npts += 1
        Nt, Ns = (r * r + s * s) % P, (u * u + v * v) % P
        M = k * Nt * Ns % P
        chk('I0', N(T) == k * Nt * Nt % P and N(S) == k * Ns * Ns % P)
        chk('I1', (F3 + F4 - 2 * M * M) % P == 0)
        chk('I2', (2 * (y3 + X3) * (y3 + Y3) - (X3 + Y3 + y3) ** 2) % P == 0)
        chk('I4', N(ad((y3, 0), Z3)) == 2 * y3 * (y3 + X3) % P and N(ad((y3, 0), m((0, P - 1), Z3))) == 2 * y3 * (y3 + Y3) % P
            and N(ad((y34, 0), Z34)) == 2 * y34 * (y34 + X34) % P)
        chk('I4sq', m(ad((y3, 0), Z3), ad((y3, 0), Z3)) == m(sc(2, Z3), ((y3 + X3) % P, 0)))
        chk('I5', X34 == A * B * (s1 * s1 - s2 * s2) % P and Y34 == 2 * N(S) * s1 * s2 % P
            and m(Z4, cj(Z3)) == (A * B * N(T) % P, 4 * t1 * t2 * s1 * s2 % P))
        zeta = sc(inv(w), ad((y34, 0), Z34))
        chk('I3zeta', m(zeta, zeta) == sc(inv(d), Z34) and N(zeta) == y34 * inv(d) % P)
        eta = m(sc(w, m(ad((y3, 0), Z3), ad((y4, 0), Z4))), ginv(sc(2, ad((y34, 0), Z34))))
        chk('I3real', eta[1] == 0)
        chk('I3', (d * (y3 + X3) * (y4 + X4) - eta[0] ** 2) % P == 0)
        wp = 2 * d * Y34 * inv(w) % P
        chk('I6', (wp * wp - 2 * d * (y34 - X34)) % P == 0)
        xi = m(zeta, sc(inv(y3), cj(Z3)))
        chk('I7a', m(xi, xi) == sc(inv(d), m(Z4, cj(Z3))) and N(xi) == y34 * inv(d) % P)
        chk('I7b', (2 * d * (y34 + k * Nt * Nt * A * B) - (2 * d * xi[0]) ** 2) % P == 0)
        # Gamma_d - Gamma'_d - (d,-1) = (d, d (y3+X3)(y4+X4)) : argument a nonzero square
        chk('S3arg_square', sq(d * (y3 + X3) * (y4 + X4)) is not None)
print('Part 1, P = 2^127 - 1: [checked, failed] per identity:', fails)

# Part 2: corner residue on D3+ at small P = 1 mod 8, sigma solved from tau (different parametrisation from the author's)
def leg(a, q):
    a %= q
    return 0 if a == 0 else (1 if pow(a, (q - 1) // 2, q) == 1 else -1)
def sqrtq(a, q):
    a %= q
    for x in range(q):
        if x * x % q == a: return x
    return None
for (k, d) in ((977, 7), (1513, 47), (617, 23), (2713, 17), (4561, 41)):
    pi = tuple(x - P if x > P // 2 else x for x in piof(k))   # undo the mod-P reduction of Part 1 (bug fix: -27 + 28i)
    for q in (73, 89, 97, 113, 137, 193, 233, 241, 257, 281):
        if k % q == 0 or d % q == 0: continue
        io = sqrtq(q - 1, q)
        pp, pm = (pi[0] + pi[1] * io) % q, (pi[0] - pi[1] * io) % q
        st = dict(pts=0, F4_2M2=0, X34nz=0, res_sq=0, ctrl_eq_dq=0)
        for _ in range(3000):
            r, s = random.randrange(q), random.randrange(q)
            tp, tm = (r + io * s) % q, (r - io * s) % q
            Tp, Tm = pp * tp * tp % q, pm * tm * tm % q
            if Tp * Tm % q == 0: continue
            # Z3_+ = t1 T_+ + t2 T_- = 0 with t1 = (Sp+Sm)/2, t2 = (Sp-Sm)/(2 io): (Tp - io Tm) Sp + (Tp + io Tm) Sm = 0 (times 1/2)
            c1, c2 = (Tp - io * Tm) % q, (Tp + io * Tm) % q
            if c1 == 0 or c2 == 0: continue
            # Sp/Sm = -c2/c1, Sp = pp sp^2, Sm = pm sm^2 -> (sp/sm)^2 = -c2 pm / (c1 pp)
            x = sqrtq(-c2 * pm * pow(c1 * pp, q - 2, q), q)
            if x is None or x == 0: continue
            sm = random.randrange(1, q); sp = x * sm % q
            Sp, Sm = pp * sp * sp % q, pm * sm * sm % q
            i2 = pow(2, q - 2, q); i2i = pow(2 * io, q - 2, q)
            s1, s2 = (Tp + Tm) * i2 % q, (Tp - Tm) * i2i % q
            t1, t2 = (Sp + Sm) * i2 % q, (Sp - Sm) * i2i % q
            A, B = (t1 + t2) % q, (t1 - t2) % q
            X3, Y3, X4, Y4 = A * s1 % q, B * s2 % q, B * s1 % q, A * s2 % q
            assert (X3 + io * Y3) % q == 0
            u, v = (sp + sm) * i2 % q, (sp - sm) * i2i % q
            Nt, Ns = (r * r + s * s) % q, (u * u + v * v) % q
            M = k * Nt * Ns % q
            F4 = (X4 * X4 + Y4 * Y4) % q
            if M == 0 or s1 * s2 % q == 0 or F4 == 0 or leg(F4, q) != 1: continue
            X34 = (X3 * X4 - Y3 * Y4) % q
            if leg(2 * d * X34, q) != 1: continue
            st['pts'] += 1
            st['F4_2M2'] += (F4 - 2 * M * M) % q == 0
            st['X34nz'] += X34 != 0
            st['res_sq'] += leg(2 * k * d * s1 * s2, q) == 1
            st['ctrl_eq_dq'] += leg(2 * k * s1 * s2, q) == leg(d, q)
        print('Part 2 k=%d d=%d q=%d (d/q)=%+d' % (k, d, q, leg(d, q)), st, flush=True)
