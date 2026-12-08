# Written with Claude (an AI model). push4_twist step 1: the twisted parametrisation of squares violating the
# corner law. Checks (a) symbolic corner identity for general (T, S); (b) random violating edge pairs decompose as
# alpha' = c u T S, beta' = c u' T conj(S) with T, S in the class of pi (N(pi) = k); (c) >= 20 random 3x3 arrays
# built from (pi, tau, sigma) with k != 1: magic, 5 central conditions, corners = {N(Z_j)}, corner law violated;
# (d) W_{pi,pi'} = W_{pi,pi} = W_{conj pi, pi} (class argument), checked on examples.
import random, math, sys
import sympy as sp
random.seed(48151623)

def mul(x, y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def conj(x): return (x[0], -x[1])
def add(x, y): return (x[0]+y[0], x[1]+y[1])
def N(x): return x[0]*x[0]+x[1]*x[1]
def sc(c, x): return (c*x[0], c*x[1])
def rdiv(a, b): return (2*a+b)//(2*b)
def gdivmod(x, y):
    n = N(y); num = mul(x, conj(y)); q = (rdiv(num[0], n), rdiv(num[1], n)); r = add(x, sc(-1, mul(q, y))); return q, r
def gdiv_exact(x, y):
    n = N(y); num = mul(x, conj(y)); assert num[0] % n == 0 and num[1] % n == 0, (x, y); return (num[0]//n, num[1]//n)
def ggcd(x, y):
    while y != (0, 0):
        _, r = gdivmod(x, y); x, y = y, r
    return x
UNITS = [(1, 0), (0, 1), (-1, 0), (0, -1)]
def issq(n):
    if n < 0: return False
    r = math.isqrt(n); return r*r == n
def sq_or_2sq(n): return issq(n) or (n % 2 == 0 and issq(n//2))
def core(n):
    n = abs(n); r = 1
    for p, e in sp.factorint(n).items():
        if e % 2: r *= p
    return r

fails = 0
# ---------------- (a) symbolic: corners of the square built from (T, S) ----------------
s1, s2, t1, t2 = sp.symbols('s1 s2 t1 t2', real=True)
I = sp.I
T = s1 + I*s2; S = t1 + I*t2
al = sp.expand((1+I)*T*S); be = sp.expand((1+I)*T*sp.conjugate(S))
b_, h_ = sp.re(al), sp.im(al); d_, f_ = sp.re(be), sp.im(be)
E = sp.expand((s1**2+s2**2)*(t1**2+t2**2))          # e^2 = N(T) N(S)
# middle column b^2 + h^2 = 2E, middle row d^2 + f^2 = 2E
assert sp.expand(b_**2+h_**2-2*E) == 0 and sp.expand(d_**2+f_**2-2*E) == 0
corners = [sp.expand((h_**2+f_**2)/2), sp.expand((b_**2+d_**2)/2), sp.expand((h_**2+d_**2)/2), sp.expand((b_**2+f_**2)/2)]
a = s1+s2; b = s1-s2
Z1 = a*t1 + I*b*t2; Z2 = b*t1 + I*a*t2                      # = s1 S + s2 conj S, s1 S - s2 conj S
Z3 = (b*S + I*a*sp.conjugate(S))/(1+I); Z4 = (a*S - I*b*sp.conjugate(S))/(1-I)
NZ = [sp.expand(sp.simplify(z*sp.conjugate(z))) for z in (Z1, Z2, Z3, Z4)]
ok_a = sorted(map(str, corners)) == sorted(map(str, NZ))
# angle form: corners = E +- Im(T^2) Re(S^2), E +- Re(T^2) Im(S^2)
T2 = sp.expand(T**2); S2 = sp.expand(S**2)
ang = [sp.expand(E + sp.im(T2)*sp.re(S2)), sp.expand(E - sp.im(T2)*sp.re(S2)),
       sp.expand(E + sp.re(T2)*sp.im(S2)), sp.expand(E - sp.re(T2)*sp.im(S2))]
ok_ang = sorted(map(str, ang)) == sorted(map(str, NZ))
print('(a) symbolic: corners of the (T,S)-square = {N(Z1..Z4)} with Z_j the W formulas, s1+is2 = T, t1+it2 = S:', ok_a,
      '; angle form:', ok_ang)
if not (ok_a and ok_ang): fails += 1

# ---------------- helpers for (b), (c) ----------------
def sqrt_unit_sq(g):
    """g = unit * x^2 with x in Z[i]? return x or None"""
    n = N(g)
    if not issq(n): return None
    m = math.isqrt(n)
    r = math.isqrt(m)
    for A in range(-r-1, r+2):
        B2 = m - A*A
        if B2 < 0 or not issq(B2): continue
        for B in {math.isqrt(B2), -math.isqrt(B2)}:
            x = (A, B); xx = mul(x, x)
            for u in UNITS:
                if mul(u, xx) == g: return x
    return None

def split_primes_of(g):
    """factor Gaussian integer g into Gaussian primes (list of (prime, exponent)), via rational factorisation of N(g)"""
    out = []
    n = N(g)
    for p, e in sp.factorint(n).items():
        if p == 2:
            pr = [(1, 1)]
        elif p % 4 == 3:
            pr = [(p, 0)]
        else:
            # find pi with N(pi) = p
            x = int(sp.sqrt_mod(-1, p)); pi = ggcd((p, 0), (x, 1)); pr = [pi, conj(pi)]
        for q in pr:
            k = 0
            while True:
                qq, rr = gdivmod(g, q)
                if rr == (0, 0) and N(qq) < N(g): g = qq; k += 1
                else: break
            if k: out.append((q, k))
    return out, g

def square_cells(alpha, beta):
    b, h = alpha; d, f = beta; E2 = (N(alpha))//2
    assert N(alpha) == N(beta) and N(alpha) % 2 == 0
    U = (h*h-b*b+f*f-d*d); V = (h*h-b*b-f*f+d*d)
    assert U % 4 == 0 and V % 4 == 0; U //= 4; V //= 4
    cells = [E2+U, b*b, E2+V, d*d, E2, f*f, E2-V, h*h, E2-U]
    A, B, C, D, EE, F, G, H, I_ = cells; Tt = 3*E2
    magic = (A+B+C == Tt and D+EE+F == Tt and G+H+I_ == Tt and A+D+G == Tt and B+EE+H == Tt and C+F+I_ == Tt
             and A+EE+I_ == Tt and C+EE+G == Tt)
    return cells, magic

def Zs(Tg, Sg):
    s1_, s2_ = Tg; t1_, t2_ = Sg; a_, b_ = s1_+s2_, s1_-s2_
    Z1 = (a_*t1_, b_*t2_); Z2 = (b_*t1_, a_*t2_)
    Sc = conj(Sg)
    num3 = add(sc(b_, Sg), mul((0, a_), Sc)); Z3 = gdiv_exact(num3, (1, 1))
    num4 = add(sc(a_, Sg), mul((0, -b_), Sc)); Z4 = gdiv_exact(num4, (1, -1))
    return Z1, Z2, Z3, Z4

# ---------------- (b) random edge pairs of norm e^2 that VIOLATE the corner law ----------------
def reps_of_norm(n):
    out = []; r = math.isqrt(n)
    for A in range(-r, r+1):
        B2 = n - A*A
        if issq(B2):
            B = math.isqrt(B2); out.append((A, B))
            if B: out.append((A, -B))
    return out
es = [17*41, 5*13*17, 17*73, 41*89, 5*17*41, 13*17*29, 17*97, 73*89, 5*5*17*13]
stat = dict(pairs=0, violating=0, Wk_form=0, k_odd_all_1mod4=0)
kset = {}
for e in es:
    R = reps_of_norm(e*e)
    for _ in range(300):
        a1 = random.choice(R); b1 = random.choice(R)
        if add(a1, b1) == (0, 0) or add(a1, conj(b1)) == (0, 0): continue
        stat['pairs'] += 1
        g = ggcd(a1, b1); rho = gdiv_exact(a1, g); rho2 = gdiv_exact(b1, g)
        if not any(mul(u, conj(rho)) == rho2 for u in UNITS): fails += 1; print('rho2 != unit conj rho'); continue
        if sq_or_2sq(N(rho)): continue
        stat['violating'] += 1
        # rho = unit * pi * delta^2 with pi squarefree product of split primes (no conjugate pairs)
        fr, ur = split_primes_of(rho)
        pi = (1, 0); delta = (1, 0)
        for q, k in fr:
            if k % 2: pi = mul(pi, q)
            for _ in range(k//2): delta = mul(delta, q)
        # g = c * unit * pi' * eps^2: remove rational content and conjugate pairs
        fg, ug = split_primes_of(g)
        c = 1; pip = (1, 0); eps = (1, 0)
        dd = {}
        for q, k in fg: dd[q] = k
        done = set()
        for q, k in fg:
            if q in done: continue
            if q[1] == 0 or N(q) == 2:   # inert prime p (q=(p,0)) or 1+i
                if N(q) == 2:
                    c2 = k // 2; c *= 2**c2  # (1+i)^2 = 2i
                    if k % 2: pip = mul(pip, q)
                else:
                    c *= q[0]**k
                done.add(q); continue
            qc = conj(q)
            # pair up q, conj q (note conj q may be an associate listed differently)
            kc = 0; qcl = None
            for q2, k2 in fg:
                if any(mul(u, qc) == q2 for u in UNITS): kc, qcl = k2, q2
            mn = min(k, kc); c *= N(q)**mn
            ex, base = (k-mn, q) if k > mn else (kc-mn, qcl)
            if ex % 2: pip = mul(pip, base)
            for _ in range(ex//2): eps = mul(eps, base)
            done.add(q)
            if qcl is not None: done.add(qcl)
        kk = N(pi)
        ok = (N(pip) == kk) and all(p % 4 == 1 for p in sp.factorint(kk))
        # W_k form: alpha' = c * unit * (pip pi)(eps delta)^2, beta' = c * unit * (pip conj pi)(eps conj delta)^2
        Tg = mul(pip, mul(eps, eps)); Sg = mul(pi, mul(delta, delta))
        A_ = sc(c, mul(Tg, Sg)); B_ = sc(c, mul(Tg, conj(Sg)))
        okA = any(mul(u, A_) == a1 for u in UNITS); okB = any(mul(u, B_) == b1 for u in UNITS)
        if ok and okA and okB: stat['Wk_form'] += 1; kset[kk] = kset.get(kk, 0)+1
        else: fails += 1; print('decomposition failed', a1, b1, pi, pip, c, ok, okA, okB)
print('(b) random edge pairs:', stat, 'k values:', dict(sorted(kset.items())))

# ---------------- (c) arrays built from (pi, tau, sigma), k != 1 ----------------
gprimes = {}
for p in [17, 41, 73, 89, 97, 113, 13, 5, 29, 37, 5233, 2753, 3761]:
    x = int(sp.sqrt_mod(-1, p)); gprimes[p] = ggcd((p, 0), (x, 1))
built = 0; badc = 0
for trial in range(60):
    ps = random.sample([17, 41, 73, 89, 97, 113, 5233, 2753, 3761, 13, 5, 29], random.choice([1, 1, 2]))
    pi = (1, 0)
    for p in ps: pi = mul(pi, gprimes[p] if random.random() < .5 else conj(gprimes[p]))
    # pi' : same primes, independent choice of conjugates
    pip = (1, 0)
    for p in ps: pip = mul(pip, gprimes[p] if random.random() < .5 else conj(gprimes[p]))
    tau = (random.randint(1, 40), random.randint(-40, 40)); sig = (random.randint(1, 40), random.randint(-40, 40))
    u1 = random.choice(UNITS); u2 = random.choice(UNITS); c = random.randint(1, 5)
    Tg = mul(pip, mul(tau, tau)); Sg = mul(pi, mul(sig, sig))
    ap = sc(c, mul(u1, mul(Tg, Sg))); bp = sc(c, mul(u2, mul(Tg, conj(Sg))))
    alpha = mul((1, 1), ap); beta = mul((1, 1), bp)
    cells, magic = square_cells(alpha, beta)
    e2 = cells[4]; kk = N(pi)
    centre_sq = issq(e2)
    Z = Zs(Tg, Sg)
    corners = sorted([cells[0], cells[2], cells[6], cells[8]])
    cz = sorted([c*c*N(z) for z in Z])
    # corner law: m^2+n^2 for ratio (z2+z4):(z8+z6) and (z2+z4):(z8-z6) -> sq or 2 sq ?
    bb, hh = alpha; dd, ff = beta
    r1 = (bb+dd, hh+ff); r2 = (bb+dd, hh-ff)
    def law(r):
        g0 = math.gcd(r[0], r[1]); return sq_or_2sq(N(r)//(g0*g0)) if g0 else None
    viol = (law(r1) is False) and (law(r2) is False)
    ok = magic and centre_sq and corners == cz and viol and kk > 1
    built += 1
    if not ok: badc += 1; print('array fail', ps, tau, sig, magic, centre_sq, corners == cz, viol)
print('(c) arrays from (pi, pi\', tau, sigma, units, c), k in products of 1-2 split primes:', built, 'built, failures', badc)
fails += badc

# ---------------- (d) pi' choice does not matter: conj(pi) tau^2 = p * pi * (tau/pi)^2 ----------------
cnt = 0
for p, pi in gprimes.items():
    for _ in range(5):
        tau = (random.randint(1, 30), random.randint(-30, 30))
        lhs = mul(conj(pi), mul(tau, tau))
        # p * pi * (tau/pi)^2 = p * tau^2 / pi = conj(pi) tau^2  (exact in Q(i))
        num = mul(sc(p, (1, 0)), mul(tau, tau))
        assert gdiv_exact(num, pi) == lhs
        cnt += 1
print('(d) conj(pi) tau^2 = p * pi * (tau/pi)^2 checked on', cnt, 'cases')
print('TOTAL FAILS', fails)
