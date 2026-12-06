# Written by an AI model (refk12), not read by a person.
"""Exact everywhere-local witnesses for elements of Sel^2(E), E : y^2 = x(x^2 + a x + b), a^2 - 4b = f^2 D (D not
a square), in the (d, k) form of K12's checker: the class (d, 2kd*eta_d) in Q*/Q*^2 x K*/K*^2, K = Q(sqrt D).

(d, k) is in Sel^2(E) iff for every place v there is P in E(Q_v), x(P) != 0, with x(P) = d and x(P) - theta =
2kd*eta_d modulo squares (theta = (-a + f sqrt D)/2).  At an odd prime v not dividing b D f d c k the class is a
unit class with square norm, which is in the local image at a place of good reduction; so only infinity and the
primes of 2 b D f d c k are tested.  Each witness is a rational x with: x(x^2+ax+b) a square in Q_v, x/d a square
in Q_v, and z = (x - theta) * 2kd*eta_d a square in K_v -- each test exact (p-adic square roots carried to a
precision that is checked to decide the class; an undecided test counts as a failure, so a reported witness is
always genuine).  Candidates (d, k): the survivors of K12's generator (whose exclusion tests are proved sound in
Lean, so pruning by them loses nothing); the witnesses are found by this code alone.
usage: python3 -I lift_witness.py a b"""
import sys, math, random, importlib.util, io
import os  # i21
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # i21
from isog_sel import vp, is_sq_Qp, primes_of
import sympy
spec = importlib.util.spec_from_file_location('gq', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'lean_rank', 'scripts', 'gen_quad_cert.py'))  # i21: the repository's (REFK12 used its worktree's, an earlier version)
gq = importlib.util.module_from_spec(spec); spec.loader.exec_module(gq)

PREC = 60

def sqrt_mod_pk(u, p, P):
    """r with r^2 = u mod p^P (u a p-adic unit square; p = 2: u = 1 mod 8)"""
    if p == 2:
        r = 1
        for kk in range(3, P):
            if (r * r - u) % (2 ** (kk + 1)): r += 2 ** (kk - 1)
        assert (r * r - u) % 2 ** P == 0
        return r
    r = int(sympy.sqrt_mod(u % p, p)); pk = p
    while pk < p ** P:
        pk = min(pk * pk, p ** P)
        r = (r - (r * r - u) * pow(2 * r, -1, pk)) % pk
    return r

def decide_sq(p, t_num, err_val):
    """t known up to an error of valuation >= err_val (t_num an integer approximation); True/False if decided."""
    if t_num == 0: return None
    v = vp(p, t_num)
    need = 3 if p == 2 else 1
    if v + need >= err_val: return None
    if v % 2: return False
    u = t_num // p ** v
    return (u % 8 == 1) if p == 2 else pow(u % p, (p - 1) // 2, p) == 1

def is_sq_Kv(p, D, z1, z2):
    """sufficient test: is z1 + z2 sqrt(D) (integers) a square in K_v = Q_p[sqrt D]?  True only if proved."""
    N = z1 * z1 - D * z2 * z2
    if N == 0: return False
    if is_sq_Qp(p, D):
        # split: components z1 +- z2 s, s = sqrt(D) in Z_p
        k = vp(p, D) // 2; u = D // p ** (2 * k)
        r = sqrt_mod_pk(u, p, PREC); s = p ** k * r          # s^2 = D mod p^(2k+PREC); |s - s0| <= p^-(k+PREC-1)
        errv = vp(p, z2) + k + PREC - 2 if z2 else 10 ** 9
        for sg in (1, -1):
            if decide_sq(p, z1 + sg * z2 * s, errv) is not True: return False
        return True
    if not is_sq_Qp(p, N): return False
    k = vp(p, N) // 2; u = N // p ** (2 * k)
    r = sqrt_mod_pk(u, p, PREC); n = p ** k * r
    errv = k + PREC - 2
    for sg in (1, -1):
        if decide_sq(p, 2 * (z1 + sg * n), errv) is True: return True   # (z1 + n + z2 w)^2 = 2(z1 + n) z
    return False

def witness(v, a, b, f, D, d, k, eta, rng, tries):
    h1, h2 = eta
    fx = lambda x: x * (x * x + a * x + b)
    for it in range(tries):
        if v == 0:
            x = Fr(rng.randint(-10**9, 10**9), rng.randint(1, 1000)) * Fr(10) ** rng.randint(-30, 40)
            if D > 0 and rng.random() < 0.6:
                sq = Fr(math.isqrt(D * f * f * 10**60), 10**30)
                x = rng.choice([Fr(0), (-a + sq) / 2, (-a - sq) / 2]) + Fr(rng.randint(-10**6, 10**6), 10**6) * Fr(10) ** rng.randint(-40, 30)
        else:
            m = rng.randint(1, v ** 10 if v < 10**4 else 10**12)
            c = rng.random()
            if c < 0.4: x = Fr(d) * Fr(m) ** 2 * Fr(v) ** (2 * rng.randint(-8, 15))
            elif c < 0.7: x = Fr(d) * (1 + Fr(v) ** rng.randint(1, 30) * m) * Fr(v) ** (2 * rng.randint(-10, 15))
            else: x = Fr(m) * Fr(v) ** rng.randint(-12, 30)
        if x == 0: continue
        F = fx(x)
        if F == 0: continue
        # z = (x - theta) * 2 k d eta = ((2x + a) - f w)/2 * 2kd (h1 + h2 w), w = sqrt D
        A1, A2 = (2 * x + a), Fr(-f)
        z1 = (A1 * h1 + D * A2 * h2) * k * d
        z2 = (A1 * h2 + A2 * h1) * k * d
        if v == 0:
            if F <= 0 or x / d <= 0: continue
            if D < 0: return x
            s = math.sqrt(D)
            e1, e2 = float(z1) + float(z2) * s, float(z1) - float(z2) * s
            # exact sign check: e = z1 + z2 sqrt(D) > 0 iff ...
            def pos(p1, p2):
                if p1 >= 0 and p2 >= 0: return p1 + p2 != 0
                if p1 <= 0 and p2 <= 0: return False
                return (p1 > 0 and p1 * p1 > D * p2 * p2) or (p1 < 0 and D * p2 * p2 > p1 * p1)
            if pos(z1, z2) and pos(z1, -z2): return x
            continue
        if not is_sq_Qp(v, F) or not is_sq_Qp(v, x / d): continue
        den = math.lcm(z1.denominator, z2.denominator)
        if is_sq_Kv(v, D, int(z1 * den * den), int(z2 * den * den)): return x
    return None

def main():
    a, b = int(sys.argv[1]), int(sys.argv[2])
    C = gq.build(a, b, 64, io.StringIO())
    D, f = C['D'], C['f']
    cands = [(d, k) for (d, k) in C['surv']] + [(1, t[0]) for t in C['triv']]
    print('D', D, 'f', f, 'survivors', C['surv'], 'trivial', C['triv'])
    rng = random.Random(3)
    found = []
    for (d, k) in cands:
        eta = C['eta'][d]['eta']; c = C['eta'][d]['c']
        assert eta[0] ** 2 - D * eta[1] ** 2 == d * c * c
        places = [0] + primes_of(2 * b * D * f * d * c * k)
        wit = {}
        for v in places:
            x = witness(v, a, b, f, D, d, k, eta, rng, 20000)
            if x is None: break
            wit[v] = x
        ok = len(wit) == len(places)
        print((d, k), 'everywhere locally soluble (witnesses found)' if ok else f'no witness at {v}', {v: str(x)[:40] for v, x in wit.items()} if ok else '')
        if ok: found.append((d, k))
    print('Selmer elements with witnesses:', found)

main()
